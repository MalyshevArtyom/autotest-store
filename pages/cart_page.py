import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
from selenium.webdriver.chrome.service import Service
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Cart_page(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    #Locators
    buy_button_cart = "//span[@onclick='oneClickBuyBasket()']"
    name_cart = "//input[@name='ONE_CLICK_BUY[NAME]']"
    phone_cart = "//input[@name='ONE_CLICK_BUY[PHONE]']"

    #Getters
    def get_buy_button_cart(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.buy_button_cart)))

    def get_name_cart(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.name_cart)))

    def get_phone_cart(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.phone_cart)))

    #Actions

    def click_buy_button_cart(self): # Ввод в поиск сайта
        self.get_buy_button_cart().click()
        print("Click buy button cart")

    def input_name_cart(self, buy_name): # Выбор цвета
        self.get_name_cart().send_keys(buy_name)
        print("Enter Name")

    def input_phone_cart(self, buy_phone): # Выбор цвета
        self.get_phone_cart().send_keys(buy_phone)
        print("Enter phone cart")

    #Methods

    def cart_product(self):
        self.get_current_url()
        self.click_buy_button_cart()
        self.input_name_cart("Test")
        self.input_phone_cart("7878787878")
        self.get_screenshot()

