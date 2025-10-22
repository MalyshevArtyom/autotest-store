import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
from selenium.webdriver.chrome.service import Service
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base

logins = ["no10a.benza@gmail.com"]
password = "Testuser25"

class Login_page(Base):

    url = 'https://pnz.stores-apple.com/'
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    #Locators
    sign_in_main = "//*[@id='header']/div/div[1]/div/div/div[5]/div/div[1]/div/div/a" # Сорри я пытался использовать все теги возможные, открыло только так
    email = "//input[@id='USER_LOGIN_POPUP']"
    password = "//input[@id='USER_PASSWORD_POPUP']"
    sign_in_button = "//button[@name='Login1']"
    main_word = "//a[@class='main-top-thumb__btn']"

    #Getters
    def get_sign_in_main(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.sign_in_main)))

    def get_email(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.email)))

    def get_password(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.password)))

    def get_sign_in_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.sign_in_button)))

    def get_main_word(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.main_word)))

    #Actions

    def click_sign_in_main(self): # Нажатие на кнопку Sing in
        self.get_sign_in_main().click()
        print("Click Sign In Main Button")

    def input_get_email(self, sign_in_main): # Ввод почты
        self.get_email().send_keys(sign_in_main)
        print("Input Email")

    def input_password(self, password): # Ввод пароля
        self.get_password().send_keys(password)
        print("Input Password")

    def click_sign_in_button(self): # Нажатие кнопки Войти
        self.get_sign_in_button().click()
        print("Click Sign in Button")

    #Methods

    def authorization(self):
        self.driver.get(self.url)
        self.driver.maximize_window()
        self.get_current_url()
        self.click_sign_in_main()
        self.input_get_email("no10a.benza@gmail.com")
        self.input_password("Testuser25")
        self.click_sign_in_button()
        self.assert_word(self.get_main_word(), "Выбрать устройство")
        sleep(1)
        self.get_screenshot()
