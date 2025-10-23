from django.db import models
from django.conf import settings


class Strategy(models.Model):
    name = models.CharField(max_length=100, verbose_name="策略名称")
    code = models.TextField(verbose_name="策略代码")
    description = models.TextField(blank=True, verbose_name="策略描述")
    creator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="strategies",
        verbose_name="创建者"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")
    is_public = models.BooleanField(default=False, verbose_name="是否公开")

    class Meta:
        verbose_name = "策略"
        verbose_name_plural = "策略"
        indexes = [
            models.Index(fields=['creator', 'created_at']),  # 优化查询
        ]

    def __str__(self):
        return f"{self.name}（{self.creator.username}）"

# Create your models here.
