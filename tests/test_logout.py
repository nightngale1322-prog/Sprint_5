import pytest
from selenium import webdriver
from locators import Locators
from selenium.webdriver.common.by import By
import random as r
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class TestLogout:
    def test_existing_user_logout_success(self,driver):
        email = 'alealeale1999@email.ru'
        password = 'Nob0dy12345'
        url = 'https://qa-desk.stand.praktikum-services.ru'
        driver.get(url)
        driver.implicitly_wait(5)
        driver.find_element(By.XPATH, Locators.BUTTON_IN_AND_REGISTRATION).click()
        driver.find_element(By.XPATH,Locators.EMAIL_FIELD_LOGIN).send_keys(email)
        driver.find_element(By.XPATH, Locators.PASSWORD_FIELD_LOGIN).send_keys(password)
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH,Locators.BUTTON_LOGIN)))
        driver.find_element(By.XPATH, Locators.BUTTON_LOGIN).click() 
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located((By.XPATH,Locators.BUTTON_CREATE_AD)))
        driver.find_element(By.XPATH, Locators.BUTTON_LOGOUT).click()
        assert driver.find_element(By.XPATH, Locators.BUTTON_IN_AND_REGISTRATION)
    