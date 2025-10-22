import datetime

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
from selenium.webdriver.chrome.service import Service
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import Login_page
from pages.main_page import Main_page
from pages.product_page import Product_page
from pages.cart_page import Cart_page


# @pytest.mark.order(3)
def test_buy_product_1(set_up, set_group):
    options = webdriver.FirefoxOptions()
    driver = webdriver.Firefox(options=options)

    print("Start Test 1")

    login = Login_page(driver)
    login.authorization()

    mp = Main_page(driver)
    mp.select_product()

    p = Product_page(driver)
    p.buy_product()

    cp = Cart_page(driver)
    cp.cart_product()

    # cip = Client_information_page(driver)
    # cip.input_information()
    #
    # p = Payment_page(driver)
    # p.select_payment()
    #
    # f = Finish_page(driver)
    # f.finish()





# WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//button[@id="visibleAfter"]')))