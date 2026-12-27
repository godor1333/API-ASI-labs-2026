"""Тесты главной страницы https://api.nntu.ru/"""
import os
import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://api.nntu.ru/"
WORDS = ["политехнический", "абитуриент", "сведения об образовательной организации"]
if os.environ.get("BREAK"):          # преднамеренная ошибка для отчета
    WORDS[0] = "космодром"


@pytest.fixture(scope="module")
def page():
    driver = webdriver.Chrome()
    driver.set_window_size(1100, 900)
    try:
        driver.get(URL)
        WebDriverWait(driver, 30).until(
            lambda d: d.execute_script("return document.readyState") == "complete")
        time.sleep(2)
        os.makedirs("screenshots", exist_ok=True)
        driver.save_screenshot("screenshots/page.png")
        yield driver
    finally:
        driver.quit()


def test_address(page):
    assert page.current_url.startswith(URL)


def test_title_not_empty(page):
    assert page.title.strip()


@pytest.mark.parametrize("index", [0, 1, 2], ids=["name", "applicants", "info"])
def test_text_on_page(page, index):
    text = page.find_element(By.TAG_NAME, "body").get_attribute("textContent")
    assert WORDS[index] in text.lower(), f"Не найдено: {WORDS[index]}"


def test_has_links(page):
    assert len(page.find_elements(By.CSS_SELECTOR, "a[href]")) > 10


def test_scroll_down(page):
    page.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(2)
    assert page.execute_script("return window.scrollY") > 0
