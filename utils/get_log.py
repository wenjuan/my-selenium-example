# ！/usr/bin/env python
# -*- coding: utf-8 -*-
# @File:
# @Author:
# @Desc:
import os.path
import time
import logging
from config.paths import *


class logger:
    def __init__(self):
        # 创建logger
        self.logger = logging.getLogger('flink_log')
        # 设置logger级别为DEBUG
        self.logger.setLevel(logging.DEBUG)

        # 设置日志格式
        formatter = logging.Formatter('[%(asctime)s][%(filename)s_line:%(lineno)d][%(levelname)s]: [%(message)s]')
        # 设置日志文件名，结合日志路径和当前时间生成
        logfile_name = os.path.join(LOG_PATH, f"{time.strftime('%Y-%m-%d-%H%M%S')}.log")

        # 创建文件处理器
        self.fh = logging.FileHandler(logfile_name, mode='a', encoding='utf-8')
        # 设置文件处理器级别为INFO
        self.fh.setLevel(logging.INFO)
        # 设置文件处理器的日志格式
        self.fh.setFormatter(formatter)
        # 将文件处理器添加到logger中
        self.logger.addHandler(self.fh)

        # console
        self.ch = logging.StreamHandler()
        self.ch.setLevel(logging.INFO)
        self.ch.setFormatter(formatter)
        self.logger.addHandler(self.ch)

logger = logger().logger