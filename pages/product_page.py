import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
from selenium.webdriver.chrome.service import Service
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Product_page(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    #Locators
    buy_button = "/html/body/div[6]/div[8]/div[2]/div/div/div/div/div[2]/div/div/div[2]/div/div[3]/div[1]/div[1]/div[2]"
    cart_button = "/html/body/div[6]/div[2]/header/div/div[1]/div/div/div[5]/div/div[3]/a"
    modal_window = "//a[@class='jsRemoveCookie']"

    #Getters
    def get_buy_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.buy_button)))

    def get_cart_button(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.cart_button)))

    def get_modal_window(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.modal_window)))

    #Actions

    def click_buy_button(self): # Ввод в поиск сайта
        self.get_buy_button().click()
        print("Click buy button")

    def click_cart_button(self): # Выбор цвета
        self.get_cart_button().click()
        print("Click color")

    def click_modal_window(self): # Выбор цвета
        self.get_modal_window().click()
        print("Click modal window")

    #Methods

    def buy_product(self):
        self.get_current_url()
        sleep(1)
        self.click_modal_window()
        self.click_buy_button()
        sleep(1)
        # self.click_cart_button()
