

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InfrastructureComponentComponent(enum.StrEnum):
    WEB_API = "web_api"
    REDIS = "redis"
    CELERY_WORKER = "celery_worker"
    TASK_DATABASE = "task_database"
    USER_DATABASE = "user_database"
    TASK_STORAGE = "task_storage"
    RESULT_STORAGE = "result_storage"
    SCRATCH_STORAGE = "scratch_storage"
    SLURM_CONTROLLER = "slurm_controller"
    SLURM_SUBMISSION = "slurm_submission"
    GPU_INVENTORY = "gpu_inventory"

    def visit(
        self,
        web_api: typing.Callable[[], T_Result],
        redis: typing.Callable[[], T_Result],
        celery_worker: typing.Callable[[], T_Result],
        task_database: typing.Callable[[], T_Result],
        user_database: typing.Callable[[], T_Result],
        task_storage: typing.Callable[[], T_Result],
        result_storage: typing.Callable[[], T_Result],
        scratch_storage: typing.Callable[[], T_Result],
        slurm_controller: typing.Callable[[], T_Result],
        slurm_submission: typing.Callable[[], T_Result],
        gpu_inventory: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InfrastructureComponentComponent.WEB_API:
            return web_api()
        if self is InfrastructureComponentComponent.REDIS:
            return redis()
        if self is InfrastructureComponentComponent.CELERY_WORKER:
            return celery_worker()
        if self is InfrastructureComponentComponent.TASK_DATABASE:
            return task_database()
        if self is InfrastructureComponentComponent.USER_DATABASE:
            return user_database()
        if self is InfrastructureComponentComponent.TASK_STORAGE:
            return task_storage()
        if self is InfrastructureComponentComponent.RESULT_STORAGE:
            return result_storage()
        if self is InfrastructureComponentComponent.SCRATCH_STORAGE:
            return scratch_storage()
        if self is InfrastructureComponentComponent.SLURM_CONTROLLER:
            return slurm_controller()
        if self is InfrastructureComponentComponent.SLURM_SUBMISSION:
            return slurm_submission()
        if self is InfrastructureComponentComponent.GPU_INVENTORY:
            return gpu_inventory()
