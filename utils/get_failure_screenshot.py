# ！/usr/bin/env python
# -*- coding: utf-8 -*-
# @File:
# @Author:

import time
from config.paths import *


def capture_failure_screenshot(driver, case_name, prefix='screenshot'):
    file_name = f"{prefix}_{case_name}_{time.strftime('%Y-%m-%d-%H%M%S')}.png"
    screenshot_file = os.path.join(SCREENSHOT_PATH, file_name)
    driver.save_screenshot(screenshot_file)
    return screenshot_file
