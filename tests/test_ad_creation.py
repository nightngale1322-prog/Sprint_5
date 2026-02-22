import pytest
from selenium import webdriver
from locators import Locators
from selenium.webdriver.common.by import By
import random as r
import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class TestAdCreation:
    def test_ad_creation_no_login_main_page_modal_window(self,driver):
        driver.get('https://qa-desk.stand.praktikum-services.ru')
        driver.implicitly_wait(5)
        driver.find_element(By.XPATH,Locators.BUTTON_CREATE_AD_MAIN).click()   
        assert driver.find_element(By.XPATH,Locators.NO_LOGIN_AD_CREATION_WINDOW)

    def test_ad_creation_login_user_ad_added_to_my_ads(self,driver):
        wait = WebDriverWait(driver, 10)
        email = 'alealeale1999@email.ru'
        password = 'Nob0dy12345'
        name = 'Книга'
        description = 'Очень хорошая книга, мне нравится!'
        price = 300
        url = 'https://qa-desk.stand.praktikum-services.ru'
        driver.get(url)
        driver.implicitly_wait(5)
        element = driver.find_element(By.XPATH, Locators.BUTTON_CREATE_AD)
        driver.find_element(By.XPATH, Locators.BUTTON_IN_AND_REGISTRATION).click()
        driver.find_element(By.XPATH,Locators.EMAIL_FIELD_LOGIN).send_keys(email)
        driver.find_element(By.XPATH, Locators.PASSWORD_FIELD_LOGIN).send_keys(password)
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH,Locators.BUTTON_LOGIN)))
        driver.find_element(By.XPATH, Locators.BUTTON_LOGIN).click()
        time.sleep(2)
        element = driver.find_element(By.XPATH, Locators.BUTTON_CREATE_AD)
        element.click()
        driver.find_element(By.XPATH, Locators.AD_NAME_FIELD).send_keys(name)
        category_dropdown = driver.find_element(By.XPATH, Locators.DROPDOWN_CATEGORY_BOOKS)
        driver.execute_script("arguments[0].click();", category_dropdown)
        driver.find_element(By.XPATH, Locators.RADIOBUTTON_STATUS_USED).click()
        city_dropdown = driver.find_element(By.XPATH, Locators.DROPDOWN_CITY_KAZAN)
        driver.execute_script("arguments[0].click();", city_dropdown)
        driver.find_element(By.XPATH, Locators.FIELD_DESCRIPTION).send_keys(description)
        driver.find_element(By.XPATH, Locators.FIELD_PRICE).send_keys(price)
        driver.find_element(By.XPATH, Locators.BUTTON_PUBLISH_AD).click()
        time.sleep(2)
        my_profile = driver.find_element(By.CLASS_NAME, Locators.USER_AVATAR)
        driver.execute_script("arguments[0].click();", my_profile)
        my_ads = driver.find_element(By.XPATH, Locators.MY_ADS)
        driver.execute_script("arguments[0].click();", my_ads)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH,Locators.MY_AD_HEADER)))
        assert driver.find_element(By.XPATH,Locators.MY_AD_HEADER) and driver.find_elements(By.XPATH,Locators.MY_AD_PRICE)