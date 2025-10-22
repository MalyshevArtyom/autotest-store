import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
from selenium.webdriver.chrome.service import Service
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Main_page(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    #Locators
    search_field = "//input[@id='title-search-input_fixed']"
    main_word = "//h1[@id='pagetitle']"
    filter_color = "/html/body/div[6]/div[7]/div[2]/div/div/div/div/div[2]/div[2]/div/div[1]/div/div[2]/ul/li[7]"
    select_item = "//a[@class='thumb']"
    name_check = "//h1[@id='pagetitle']"


    #Getters
    def get_search_field(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.search_field)))

    def get_main_word(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.main_word)))

    def get_filter_color(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.filter_color)))

    def get_select_item(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.select_item)))
    def get_name_check(self):
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.name_check)))


    #Actions

    def click_search_field(self): # Ввод в поиск сайта
        self.get_search_field().click()
        self.get_search_field().send_keys("Смартфон Apple iPhone 17 Pro Max")
        self.get_search_field().send_keys(Keys.ENTER)
        print("Enter data search field")

    def click_filter_color(self): # Выбор цвета
        self.get_filter_color().click()
        print("Click color")

    def click_select_item(self): # Нажать на выбранный товар
        self.get_select_item().click()
        print("Select product_1")


    #Methods

    def select_product(self):
        self.get_current_url()
        sleep(1)
        self.click_search_field()
        self.assert_word(self.get_main_word(),
                         "Поиск")
        sleep(1)
        self.click_filter_color()
        self.get_current_url()
        self.get_screenshot()
        self.click_select_item()
        self.assert_word(self.get_main_word(),
                         "Смартфон Apple iPhone 17 Pro Max 256 ГБ синий eSIM")
