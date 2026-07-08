# ！/usr/bin/env python
# -*- coding: utf-8 -*-
# @File:
# @Author:
# @Desc:
import os

BASE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ALLURE_PATH = os.path.join(BASE_PATH, 'output','report')
os.makedirs(ALLURE_PATH, exist_ok=True)

LOG_PATH = os.path.join(BASE_PATH, 'output', 'logs')
os.makedirs(LOG_PATH, exist_ok=True)

ENV_FILE = os.path.join(BASE_PATH, 'config', 'env.yaml')

SCREENSHOT_PATH = os.path.join(BASE_PATH, 'output','screenshots')
os.makedirs(SCREENSHOT_PATH, exist_ok=True)
# print(BASE_PATH)