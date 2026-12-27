"""Тесты страницы расписания АПИ НГТУ, группа АСИ 23-1."""
import re

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait

URL = "https://api.nntu.ru/raspisanie"
GROUP = "АСИ 23-1"
DAYS = ["понедельник", "вторник", "среда", "четверг", "пятница", "суббота"]


def choose(driver, index, text):
    """Ждет появления списка с нужным пунктом и выбирает его."""
    def ready(d):
        lists = d.find_elements(By.TAG_NAME, "select")
        if len(lists) <= index:
            return False
        if text not in [o.text.strip() for o in Select(lists[index]).options]:
            return False
        Select(lists[index]).select_by_visible_text(text)
        return True

    WebDriverWait(driver, 30, ignored_exceptions=[Exception]).until(ready)


def body(driver):
    return driver.find_element(By.TAG_NAME, "body").text


@pytest.fixture(scope="module")
def page():
    driver = webdriver.Chrome()
    driver.set_window_size(1100, 900)
    try:
        driver.get(URL)
        choose(driver, 0, "Очная")
        choose(driver, 1, GROUP)
        choose(driver, 2, "Основное")
        WebDriverWait(driver, 30).until(
            lambda d: any(day in body(d).lower() for day in DAYS))
        yield driver
    finally:
        driver.quit()


def test_title(page):
    assert "расписание" in page.title.lower()


def test_week_parity_shown(page):
    assert re.search(r"Текущая неделя является (не)?ч[её]тной", body(page), re.I)


@pytest.mark.parametrize("index, expected", [(0, "Очная"), (1, GROUP), (2, "Основное")],
                         ids=["form", "group", "type"])
def test_selected_values(page, index, expected):
    lists = page.find_elements(By.TAG_NAME, "select")
    assert Select(lists[index]).first_selected_option.text.strip() == expected


def test_tables_have_rows(page):
    assert page.find_elements(By.CSS_SELECTOR, "table tr")


def test_has_study_days(page):
    found = [d for d in DAYS if d in body(page).lower()]
    assert len(found) >= 2, f"Найдены только дни: {found}"


def test_lesson_time_format(page):
    assert re.search(r"\b\d{1,2}[:.]\d{2}\b", body(page))


def test_sunday_expected_to_fail(page):
    """Заведомо неверное ожидание: в расписании нет воскресенья."""
    assert "воскресенье" in body(page).lower(), "Воскресенье не найдено в расписании"


@pytest.mark.skip(reason="Проверка заочной формы не входит в работу")
def test_extramural():
    pass
