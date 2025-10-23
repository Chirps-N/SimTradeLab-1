from django.db import models
from apps.strategies.models import Strategy
from django.conf import settings


class BacktestTask(models.Model):
    STATUS_CHOICES = (
        ('pending', '等待中'),
        ('running', '运行中'),
        ('completed', '已完成'),
        ('failed', '失败'),
    )

    strategy = models.ForeignKey(
        Strategy,
        on_delete=models.CASCADE,
        related_name="backtests",
        verbose_name="关联策略"
    )
    start_date = models.DateField(verbose_name="开始日期")
    end_date = models.DateField(verbose_name="结束日期")
    initial_cash = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        verbose_name="初始资金"
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name="状态"
    )
    parameters = models.JSONField(default=dict, verbose_name="回测参数")  # 存储额外参数（如滑点、手续费）
    result = models.JSONField(null=True, blank=True, verbose_name="回测结果摘要")
    log_file = models.FileField(
        upload_to='backtest_logs/%Y%m%d/',  # 按日期存储日志
        null=True,
        blank=True,
        verbose_name="回测日志"
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name="创建人"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    completed_at = models.DateTimeField(null=True, blank=True, verbose_name="完成时间")

    class Meta:
        verbose_name = "回测任务"
        verbose_name_plural = "回测任务"
# Create your models here.
