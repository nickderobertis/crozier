



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .backoff_strategy import BackoffStrategy
    from .concurrency_policy import ConcurrencyPolicy
    from .cron_dag_request import CronDagRequest
    from .dag_task_spec import DagTaskSpec
    from .dag_task_spec_dag_callbacks_item import (
        DagTaskSpecDagCallbacksItem,
        DagTaskSpecDagCallbacksItem_DynamicFanout,
        DagTaskSpecDagCallbacksItem_FanIn,
        DagTaskSpecDagCallbacksItem_Simple,
    )
    from .dead_letter_policy import DeadLetterPolicy
    from .dynamic_fan_out_callback import DynamicFanOutCallback
    from .fan_in_callback import FanInCallback
    from .http_validation_error import HttpValidationError
    from .pagination_order import PaginationOrder
    from .queue_config import QueueConfig
    from .rate_period import RatePeriod
    from .root_response import RootResponse
    from .routing_strategy import RoutingStrategy
    from .simple_callback import SimpleCallback
    from .task import Task
    from .task_config import TaskConfig
    from .task_dag_callbacks_item import (
        TaskDagCallbacksItem,
        TaskDagCallbacksItem_DynamicFanout,
        TaskDagCallbacksItem_FanIn,
        TaskDagCallbacksItem_Simple,
    )
    from .task_shutdown_policy import TaskShutdownPolicy
    from .task_status import TaskStatus
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
_dynamic_imports: typing.Dict[str, str] = {
    "BackoffStrategy": ".backoff_strategy",
    "ConcurrencyPolicy": ".concurrency_policy",
    "CronDagRequest": ".cron_dag_request",
    "DagTaskSpec": ".dag_task_spec",
    "DagTaskSpecDagCallbacksItem": ".dag_task_spec_dag_callbacks_item",
    "DagTaskSpecDagCallbacksItem_DynamicFanout": ".dag_task_spec_dag_callbacks_item",
    "DagTaskSpecDagCallbacksItem_FanIn": ".dag_task_spec_dag_callbacks_item",
    "DagTaskSpecDagCallbacksItem_Simple": ".dag_task_spec_dag_callbacks_item",
    "DeadLetterPolicy": ".dead_letter_policy",
    "DynamicFanOutCallback": ".dynamic_fan_out_callback",
    "FanInCallback": ".fan_in_callback",
    "HttpValidationError": ".http_validation_error",
    "PaginationOrder": ".pagination_order",
    "QueueConfig": ".queue_config",
    "RatePeriod": ".rate_period",
    "RootResponse": ".root_response",
    "RoutingStrategy": ".routing_strategy",
    "SimpleCallback": ".simple_callback",
    "Task": ".task",
    "TaskConfig": ".task_config",
    "TaskDagCallbacksItem": ".task_dag_callbacks_item",
    "TaskDagCallbacksItem_DynamicFanout": ".task_dag_callbacks_item",
    "TaskDagCallbacksItem_FanIn": ".task_dag_callbacks_item",
    "TaskDagCallbacksItem_Simple": ".task_dag_callbacks_item",
    "TaskShutdownPolicy": ".task_shutdown_policy",
    "TaskStatus": ".task_status",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "BackoffStrategy",
    "ConcurrencyPolicy",
    "CronDagRequest",
    "DagTaskSpec",
    "DagTaskSpecDagCallbacksItem",
    "DagTaskSpecDagCallbacksItem_DynamicFanout",
    "DagTaskSpecDagCallbacksItem_FanIn",
    "DagTaskSpecDagCallbacksItem_Simple",
    "DeadLetterPolicy",
    "DynamicFanOutCallback",
    "FanInCallback",
    "HttpValidationError",
    "PaginationOrder",
    "QueueConfig",
    "RatePeriod",
    "RootResponse",
    "RoutingStrategy",
    "SimpleCallback",
    "Task",
    "TaskConfig",
    "TaskDagCallbacksItem",
    "TaskDagCallbacksItem_DynamicFanout",
    "TaskDagCallbacksItem_FanIn",
    "TaskDagCallbacksItem_Simple",
    "TaskShutdownPolicy",
    "TaskStatus",
    "ValidationError",
    "ValidationErrorLocItem",
]
