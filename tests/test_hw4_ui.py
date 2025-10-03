# tests/test_hw4_ui.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


# ---------- фикстура браузера ----------
@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    drv = webdriver.Chrome(service=Service(ChromeDriverManager().install()),
                           options=options)
    drv.implicitly_wait(2)
    yield drv
    drv.quit()


# ---------- Задание 1: изменение текста кнопки ----------
def test_textinput_button_label_change(driver):
    driver.get("http://uitestingplayground.com/textinput")

    # 1) Вводим "ITCH" в поле
    input_box = driver.find_element(By.ID, "newButtonName")
    input_box.clear()
    input_box.send_keys("ITCH")

    # 2) Нажимаем синюю кнопку
    btn = driver.find_element(By.ID, "updatingButton")
    btn.click()

    # 3) Ждём, пока текст кнопки изменится на "ITCH", и проверяем
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element((By.ID, "updatingButton"), "ITCH")
    )
    assert btn.text == "ITCH", f"Ожидали текст 'ITCH', а получили: {btn.text!r}"


# ---------- Задание 2: проверка загрузки изображений ----------
def test_loading_images_third_alt_award(driver):
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/loading-images.html")

    wait = WebDriverWait(driver, 20)

    # 1) Ждём, пока на странице будет минимум 3 изображения в основном контенте
    wait.until(lambda d: len(d.find_elements(By.CSS_SELECTOR, "main img")) >= 3)

    # 2) Ждём полной загрузки первых трёх (complete && naturalWidth > 0)
    wait.until(
        lambda d: d.execute_script(
            "const imgs=[...document.querySelectorAll('main img')].slice(0,3);"
            "return imgs.length===3 && imgs.every(i=>i.complete && i.naturalWidth>0);"
        )
    )

    # 3) Берём третью картинку и проверяем alt
    third_img = driver.find_element(By.CSS_SELECTOR, "main img:nth-of-type(3)")
    alt = (third_img.get_attribute("alt") or "").strip().lower()
    assert alt == "award", f"alt третьего изображения = {alt!r}, ожидали 'award'"
