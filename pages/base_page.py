# ！/usr/bin/env python
# -*- coding: utf-8 -*-
# @File:
# @Author:
# @Desc:
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.get_log import logger
from selenium import webdriver
from locator.login_locator import login_locator
from time import sleep
from utils.get_env_data import *

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def find_element(self, lo_name, lo_value, doc=""):
        logger.info(f"{doc}，等待页面元素 {lo_name}。")
        try:
            WebDriverWait(self.driver, timeout=20).until(EC.visibility_of_element_located(lo_value))
            return self.driver.find_element(lo_value)
        except Exception as e:
            logger.error(f"{doc}，等待页面元素 {lo_name}失败。")
            logger.error(e)

    def click_element(self, lo_name, lo_value, doc=""):
        logger.info(f"{doc}，点击页面元素 {lo_name}。")
        try:
            self.find_element(lo_name, lo_value, doc).click()
            logger.info(f"{doc}，点击页面元素 {lo_name}成功。")
        except Exception as e:
            logger.error(f"{doc}，点击页面元素 {lo_name}失败。")
            logger.error(e)

    def input_element(self, lo_name, lo_value, text='', doc=''):
        logger.info(f"{doc}，在页面元素 {lo_name} 输入 {text}。")
        try:
            self.find_element(lo_name, lo_value, doc).send_keys(text)
            logger.info(f"{doc}，在页面元素 {lo_name} 输入 {text} 成功。")
        except Exception as e:
            logger.error(f"{doc}，在页面元素 {lo_name} 输入 {text} 失败。")
            logger.error(e)

    def double_click_element(self, lo_name, lo_value, doc=''):
        logger.info(f"{doc}，双击元素 {lo_name}。")
        try:
            element = self.find_element(lo_value, doc)
            ActionChains(self.driver).double_click(element).perform()
            logger.info(f"{doc}，双击元素 {lo_name} 成功。")
        except Exception as e:
            logger.error(f"{doc}，双击元素 {lo_name} 失败。")
            logger.error(e)

    def select_value_from_box(self, lo_name, lo_value, value, doc=''):
        logger.info(f"{doc}，从下拉框 {lo_name} 选择元素 {value}。")
        try:
            box = self.find_element(lo_value, doc)
            box.send_keys(value)
            box.send_keys(Keys.DOWN)
            box.send_keys(Keys.ENTER)
            logger.info(f"{doc}，从下拉框 {lo_name} 选择元素 {value} 成功。")
        except Exception as e:
            logger.error(f"{doc}，从下拉框 {lo_name} 选择元素 {value} 失败。")
            logger.error(e)


if __name__ == '__main__':
    test_driver = webdriver.Chrome()
    test_driver.maximize_window()
    test_driver.get('http://ebd-rtdo-stg.paic.com.cn/login?is%2Fmonitor')
    test_page = BasePage(test_driver)
    test_page.input_element(lo_name="um_locator", lo_value=login_locator['um_locator'], test_um, doc="")
    sleep(5)