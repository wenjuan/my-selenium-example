# ！/usr/bin/env python
# -*- coding: utf-8 -*-
# @File:
# @Author:
# @Desc:
from time import sleep
from utils.get_log import logger
from pages.home_page import HomePage


class TestSqlK8s:
    def test_01_sql_k8s_114_start(self, setup_testsuite, request):
        logger.info(f"---------用例：{request.node.name}---------")
        driver = setup_testsuite
        HomePage(driver).click_SQL_editor()
        sleep(18)

    def test_02_sql_k8s_114_suspend(self, setup_testsuite, request):
        logger.info(f"---------用例：{request.node.name}---------")
        sleep(30)
        assert 1 == 0