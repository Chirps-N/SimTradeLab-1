from rest_framework import serializers
from apps.strategies.models import Strategy

class StrategySerializer(serializers.ModelSerializer):
    class Meta:
        model = Strategy
        fields = ['id', 'name', 'code', 'description', 'created_at', 'is_public']
        read_only_fields = ['id', 'created_at', 'creator']  # creator 由系统自动设置

    def create(self, validated_data):
        # 自动设置创建者为当前登录用户
        validated_data['creator'] = self.context['request'].user
        return super().create(validated_data)