# ！/usr/bin/env python
# -*- coding: utf-8 -*-
# @File:
# @Author:
# @Desc:
import os
import pytest
from config.paths import *

if __name__ == '__main__':
    pytest.main(['vs', f'--alluredir={ALLURE_PATH}', '--clean-alluredir'])

# run the allure serve
# allure serve ./output/report