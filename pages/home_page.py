# ！/usr/bin/env python
# -*- coding: utf-8 -*-
# @File:
# @Author:
# @Desc:
from pages.base_page import BasePage
from locator.home_locator import home_locator
from utils.get_env_data import *


class HomePage(BasePage):
    def click_SQL_editor(self):
        doc = '主页面'
        self.click_element(lo_name='skip_intro', lo_value=home_locator['skip_intro'], doc=doc)
        self.click_element(lo_name='realtime', lo_value=home_locator['realtime'], doc=doc)
        self.click_element(lo_name='SQL_editor', lo_value=home_locator['SQL_editor'], doc=doc)