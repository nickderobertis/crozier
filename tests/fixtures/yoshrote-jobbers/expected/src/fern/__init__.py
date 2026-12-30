



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        BackoffStrategy,
        ConcurrencyPolicy,
        CronDagRequest,
        DagTaskSpec,
        DagTaskSpecDagCallbacksItem,
        DagTaskSpecDagCallbacksItem_DynamicFanout,
        DagTaskSpecDagCallbacksItem_FanIn,
        DagTaskSpecDagCallbacksItem_Simple,
        DeadLetterPolicy,
        DynamicFanOutCallback,
        FanInCallback,
        HttpValidationError,
        PaginationOrder,
        QueueConfig,
        RatePeriod,
        RootResponse,
        RoutingStrategy,
        SimpleCallback,
        Task,
        TaskConfig,
        TaskDagCallbacksItem,
        TaskDagCallbacksItem_DynamicFanout,
        TaskDagCallbacksItem_FanIn,
        TaskDagCallbacksItem_Simple,
        TaskShutdownPolicy,
        TaskStatus,
        ValidationError,
        ValidationErrorLocItem,
    )
    from .errors import UnprocessableEntityError
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BackoffStrategy": ".types",
    "ConcurrencyPolicy": ".types",
    "CronDagRequest": ".types",
    "DagTaskSpec": ".types",
    "DagTaskSpecDagCallbacksItem": ".types",
    "DagTaskSpecDagCallbacksItem_DynamicFanout": ".types",
    "DagTaskSpecDagCallbacksItem_FanIn": ".types",
    "DagTaskSpecDagCallbacksItem_Simple": ".types",
    "DeadLetterPolicy": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "DynamicFanOutCallback": ".types",
    "FanInCallback": ".types",
    "FernApi": ".client",
    "HttpValidationError": ".types",
    "PaginationOrder": ".types",
    "QueueConfig": ".types",
    "RatePeriod": ".types",
    "RootResponse": ".types",
    "RoutingStrategy": ".types",
    "SimpleCallback": ".types",
    "Task": ".types",
    "TaskConfig": ".types",
    "TaskDagCallbacksItem": ".types",
    "TaskDagCallbacksItem_DynamicFanout": ".types",
    "TaskDagCallbacksItem_FanIn": ".types",
    "TaskDagCallbacksItem_Simple": ".types",
    "TaskShutdownPolicy": ".types",
    "TaskStatus": ".types",
    "UnprocessableEntityError": ".errors",
    "ValidationError": ".types",
    "ValidationErrorLocItem": ".types",
    "__version__": ".version",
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
    "AsyncFernApi",
    "BackoffStrategy",
    "ConcurrencyPolicy",
    "CronDagRequest",
    "DagTaskSpec",
    "DagTaskSpecDagCallbacksItem",
    "DagTaskSpecDagCallbacksItem_DynamicFanout",
    "DagTaskSpecDagCallbacksItem_FanIn",
    "DagTaskSpecDagCallbacksItem_Simple",
    "DeadLetterPolicy",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "DynamicFanOutCallback",
    "FanInCallback",
    "FernApi",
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
    "UnprocessableEntityError",
    "ValidationError",
    "ValidationErrorLocItem",
    "__version__",
]
