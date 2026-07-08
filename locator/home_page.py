# ！/usr/bin/env python
# -*- coding: utf-8 -*-
# @File:
# @Author:
# @Desc:
from selenium.webdriver.common.by import By

home_locator = {
   'skip_intro': (By.XPATH, '//*[@id="app"]/div/div[3]/div/div[2]/button/span'),
   'realtime': (By.XPATH, '//*[@id="app"]/div/div[2]/div[2]/div[1]/div/ul[3]/ul/a/li/span'),
    'SQL_editor': (By.XPATH, '//*[@id="app"]/div/div[2]/div[2]/div[1]/div/ul[3]/ul[1]/a/div')
}