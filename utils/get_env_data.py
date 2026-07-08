# ！/usr/bin/env python
# -*- coding: utf-8 -*-
# @File:
# @Author:
# @Desc:
import yaml
from config.paths import *

def get_env_data(env='test_env'):
    with open(ENV_FILE) as f:
        data = yaml.safe_load(f)
        env_name = data[env]
        return env_name

flink_env_data = get_env_data('test_env')
login_url = flink_env_data['login_url']
test_um = flink_env_data['test_um']
test_pwd = flink_env_data['test_pwd']
data_center = flink_env_data['data_center']
project_name = flink_env_data['project_name']