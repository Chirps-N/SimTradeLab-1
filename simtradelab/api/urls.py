from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views.strategies import StrategyViewSet
from .views.backtests import BacktestTaskViewSet  # 假设已实现

# 注册视图集
router = DefaultRouter()
router.register(r'strategies', StrategyViewSet)
router.register(r'backtests', BacktestTaskViewSet)

urlpatterns = [
    path('', include(router.urls)),  # 所有API路由前缀为 /api/
]