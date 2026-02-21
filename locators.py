import pytest

class Locators:
#кнопки
    BUTTON_IN_AND_REGISTRATION = ".//div[1]/div/button"
    BUTTON_NO_ACCOUNT = ".//form/div[3]/button[2]"
    BUTTON_CREATE_ACCOUNT = ".//form/div[3]/button[1]"
    BUTTON_CREATE_AD_MAIN = ".//div/div[1]/button"
    BUTTON_LOGIN = ".//form/div[3]/button[1]"
    BUTTON_LOGOUT = ".//div/div[@class='columnSmall']/button"
    BUTTON_CREATE_AD = './/div/div[1]/div/button[text()="Разместить объявление"]'
    BUTTON_PUBLISH_AD = './/div[2]/div/form/button[text()="Опубликовать"]'

#поля
    EMAIL_FIELD_NO_ACC = ".//div/input[@placeholder='Введите Email']"
    EMAIL_FIELD_LOGIN = ".//div/div/input[@name='email']"
    PASSWORD_FIELD_MAIN = ".//div/input[@placeholder='Пароль']"
    PASSWORD_FIELD_SECONDARY = ".//div/input[@placeholder='Повторите пароль']"
    PASSWORD_FIELD_LOGIN = ".//div/div/input[@name='password']"
    AD_NAME_FIELD = ".//div/div/input[@placeholder='Название']"

#элементы залогиненого пользователя
    USER_NAME = "columnSmall"
    USER_AVATAR = "circleSmall"
    MY_AD_HEADER = './/div/div[1]/h2[text()="Книга"]'
    MY_AD_PRICE = './/div/div[2]/h2[text()="300 ₽"]'
    MY_ADS = './/div/div[2]/div[4]/h1[text()="Мои объявления"]'

#элементы создания объявления
    DROPDOWN_CATEGORY_BOOKS = './/form/div[2]/div[2]/div[2]/button[2]'
    DROPDOWN_CITY_KAZAN = './/div[3]/div[2]/button[6]'
    RADIOBUTTON_STATUS_USED = './/div/div[2]/label'
    FIELD_DESCRIPTION = './/div/textarea[@name="description"]'
    FIELD_PRICE = './/div[5]/div/div/input[@name="price"]'

#элементы при ошибке регистрации
    ALL_THREE_COLOUMS = ".//div[1]/div[@class='input_inputError__fLUP9']"
    ERROR_MESSAGE = ".//form/div[2]/div[1]/span"

#модальное окно при попытке создать объявление незалогином
    NO_LOGIN_AD_CREATION_WINDOW = ".//form/div[1]/h1" 
   