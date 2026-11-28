from celery import shared_task
from .models import Submission


@shared_task(bind=True, max_retries=2)
def judge_submission(self, submission_id):
    """
    代码评测异步任务
    阶段四对接 go-judge gRPC 接口，当前为占位骨架
    """
    try:
        submission = Submission.objects.get(id=submission_id)
        submission.status = "judging"
        submission.save()

        # TODO: 阶段四调用 go-judge gRPC 执行编译、运行、比对
        # 1. 拉取题目测试用例
        # 2. 构造 gRPC 请求，发送代码、限制参数、测试数据
        # 3. 接收评测结果，更新状态、得分、运行信息

        # 临时占位：评测完成后设为 pending，后续替换为真实逻辑
        submission.status = "pending"
        submission.save()

    except Exception as e:
        try:
            submission = Submission.objects.get(id=submission_id)
            submission.status = "system_error"
            submission.error_msg = str(e)
            submission.save()
        except Submission.DoesNotExist:
            pass
