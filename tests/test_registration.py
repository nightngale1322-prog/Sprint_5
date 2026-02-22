import pytest
from selenium import webdriver
from locators import Locators
from selenium.webdriver.common.by import By
import random as r
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class TestRegistration:
    def test_new_profile_registration_success (self,driver):
        email = str(r.randint(1000000,9999999)) + '@email.ru'
        password = 'qwerty12345'
        url = 'https://qa-desk.stand.praktikum-services.ru'
        driver.get(url)
        driver.implicitly_wait(5)
        driver.find_element(By.XPATH, Locators.BUTTON_IN_AND_REGISTRATION).click()
        driver.find_element(By.XPATH, Locators.BUTTON_NO_ACCOUNT).click()
        driver.find_element(By.XPATH,Locators.EMAIL_FIELD_NO_ACC).send_keys(email)
        driver.find_element(By.XPATH, Locators.PASSWORD_FIELD_MAIN).send_keys(password)
        driver.find_element(By.XPATH, Locators.PASSWORD_FIELD_SECONDARY).send_keys(password)
        driver.find_element(By.XPATH, Locators.BUTTON_CREATE_ACCOUNT).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located((By.XPATH,Locators.BUTTON_CREATE_AD)))
        assert driver.find_element(By.CLASS_NAME, Locators.USER_NAME) and driver.find_element (By.CLASS_NAME, Locators.USER_AVATAR)


    def test_new_profile_registration_invalid_email_error_and_red_empty_fields_outline(self,driver):
        email = str(r.randint(10000,99999))
        url = 'https://qa-desk.stand.praktikum-services.ru'
        driver.get(url)
        driver.implicitly_wait(5)
        driver.find_element(By.XPATH, Locators.BUTTON_IN_AND_REGISTRATION).click()
        driver.find_element(By.XPATH, Locators.BUTTON_NO_ACCOUNT).click()
        driver.find_element(By.XPATH,Locators.EMAIL_FIELD_NO_ACC).send_keys(email)
        driver.find_element(By.XPATH, Locators.BUTTON_CREATE_ACCOUNT).click()
        invalid_input = driver.find_elements(By.XPATH, Locators.ALL_THREE_COLOUMS)
        assert driver.find_element(By.XPATH, Locators.ERROR_MESSAGE) and len(invalid_input)==3


    def test_new_profile_registration_already_existing_account_error_and_red_fields_outline(self,driver):
        email = 'alealeale1999@email.ru'
        password = 'Nob0dy12345'
        url = 'https://qa-desk.stand.praktikum-services.ru'
        driver.get(url)
        driver.implicitly_wait(5)
        driver.find_element(By.XPATH, Locators.BUTTON_IN_AND_REGISTRATION).click()
        driver.find_element(By.XPATH, Locators.BUTTON_NO_ACCOUNT).click()
        driver.find_element(By.XPATH,Locators.EMAIL_FIELD_NO_ACC).send_keys(email)
        driver.find_element(By.XPATH, Locators.BUTTON_CREATE_ACCOUNT).click()
        invalid_input = driver.find_elements(By.XPATH, Locators.ALL_THREE_COLOUMS)
        assert driver.find_element(By.XPATH, Locators.ERROR_MESSAGE) and len(invalid_input)==3

