# ！/usr/bin/env python
# -*- coding: utf-8 -*-
# @File:
# @Author:
# @Desc:
import pytest
from pages.login_page import LoginPage
from utils.get_log import logger


@pytest.fixture(scope='module')
def setup_testsuite(setup_project):
    logger.info('---------开始 submit task 测试---------')
    driver = setup_project
    LoginPage(driver).login()
    yield driver
    logger.info('---------结束 submit task 测试---------')