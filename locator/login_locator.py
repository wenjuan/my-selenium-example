# ！/usr/bin/env python
# -*- coding: utf-8 -*-
# @File:
# @Author:
# @Desc:
from selenium.webdriver.common.by import By

login_locator = {
    'um_locator': (By.NAME, 'userID'),
    'pwd_locator': (By.NAME, 'password'),
    'login_btn_locator': (By.XPATH, '//*[@id="loginActivity"]/div/div[2]/div[2]/div/form/button')
}