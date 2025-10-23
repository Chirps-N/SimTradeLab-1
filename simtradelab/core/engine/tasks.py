from celery import shared_task
from django.utils import timezone
from apps.backtests.models import BacktestTask
from core.engine.backtest_engine import BacktestEngine  # 原回测引擎

@shared_task(bind=True, max_retries=3)  # 支持重试
def run_backtest_task(self, task_id):
    """执行回测任务的异步函数"""
    try:
        task = BacktestTask.objects.get(id=task_id)
        task.status = 'running'
        task.save()

        # 初始化回测引擎（传入策略代码、日期、资金等参数）
        engine = BacktestEngine(
            strategy_code=task.strategy.code,
            start_date=task.start_date,
            end_date=task.end_date,
            initial_cash=float(task.initial_cash),
            parameters=task.parameters
        )

        # 执行回测
        result = engine.run()

        # 保存回测结果
        task.status = 'completed'
        task.result = result.get_summary()  # 假设引擎有获取摘要的方法
        task.log_file = result.save_log()  # 保存日志文件
        task.completed_at = timezone.now()
        task.save()

    except Exception as e:
        # 记录错误并标记任务失败
        task.status = 'failed'
        task.result = {'error': str(e)}
        task.save()
        self.retry(exc=e, countdown=5)  # 5秒后重试