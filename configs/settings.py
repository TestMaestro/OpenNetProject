# -*- coding: UTF-8 -*-
import os
import sys

CURRENT_DIR = os.path.abspath(__file__)
PARENT_DIR = os.path.dirname(CURRENT_DIR)
PROJECT_DIR = os.path.dirname(PARENT_DIR) 

SCREENSHOT_DIR = os.path.join(PROJECT_DIR, "screenshots")
REPORT_DIR = os.path.join(PROJECT_DIR, "reports")
CONFIGS_DIR = os.path.join(PROJECT_DIR, "configs")
TESTDATA_DIR = os.path.join(PROJECT_DIR, "data")


