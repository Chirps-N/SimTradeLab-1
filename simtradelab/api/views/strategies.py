from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from apps.strategies.models import Strategy
from api.serializers.strategies import StrategySerializer
from apps.users.permissions import IsStrategyCreator  # 自定义权限

class StrategyViewSet(viewsets.ModelViewSet):
    """策略的增删改查接口"""
    serializer_class = StrategySerializer
    permission_classes = [IsAuthenticated, IsStrategyCreator]  # 登录且为创建者可操作

    def get_queryset(self):
        # 只能查看自己的策略或公开策略
        user = self.request.user
        return Strategy.objects.filter(
            models.Q(creator=user) | models.Q(is_public=True)
        )