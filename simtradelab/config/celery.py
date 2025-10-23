import os
from celery import Celery

# 设置 Django 环境变量
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# 初始化 Celery
app = Celery('simtradelab')

# 从 Django 配置中读取 Celery 配置
app.config_from_object('django.conf:settings', namespace='CELERY')

# 自动发现所有应用中的任务
app.autodiscover_tasks()