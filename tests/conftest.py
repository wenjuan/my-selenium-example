# ！/usr/bin/env python
# -*- coding: utf-8 -*-
# @File:
# @Author:
# @Desc:
import allure
import pytest
from selenium import webdriver
from utils.get_failure_screenshot import capture_failure_screenshot
from utils.get_env_data import login_url
from utils.get_log import logger

@pytest.fixture(scope="session")
def setup_project():
    logger.info("--------开始flink测试--------")
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(login_url)
    yield driver
    driver.quit()
    logger.info("--------结束flink测试--------")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # 获取测试用例执行结果的钩子函数
    outcome = yield
    report = outcome.get_result()

    if report.when == 'call' and report.failed:
        driver = None
        if hasattr(item, "funcargs") and "setup_project" in item.funcargs:
            driver = item.funcargs.get('setup_project')

        if driver is not None:
            case_name = report.head_line or report.nodeid
            screenshot_file = capture_failure_screenshot(driver, case_name)
            allure.attach.file(
                screenshot_file,
                name="Failure Screenshot",
                attachment_type=allure.attachment_type.PNG
            )