# ！/usr/bin/env python
# -*- coding: utf-8 -*-
# @File:
# @Author:
# @Desc:
from page.base_page import BasePage
from locator.login_locator import *


class LoginPage(BasePage):

    def login(self, um, pwd):
        doc = '登录页面'
        self.input_element('um_locator', login_locator['um_locator'], um, doc)
        self.input_element('pwd_locator', login_locator['pwd_locator'], pwd, doc)
        self.click_element('login_btn_locator', login_locator['login_btn_locator'], doc)