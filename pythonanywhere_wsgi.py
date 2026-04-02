# PythonAnywhere WSGI 配置文件
# 将此文件放在 /var/www/username_pythonanywhere_com_wsgi.py

import sys
import os

# 添加项目路径
path = '/home/username/simulation_of_prisoner_dilemma'
if path not in sys.path:
    sys.path.insert(0, path)

# 切换到项目目录
os.chdir(path)

# 导入 Flask 应用
from web.app import app as application
