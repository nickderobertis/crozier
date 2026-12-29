



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .bad_request_error_body import BadRequestErrorBody
    from .constraint_violation_problem import ConstraintViolationProblem
    from .event import Event
    from .event_type import EventType
    from .executing_user import ExecutingUser
    from .executing_user_type import ExecutingUserType
    from .metadata import Metadata
    from .page_event import PageEvent
    from .pageable_object import PageableObject
    from .problem import Problem
    from .sort_object import SortObject
    from .throwable_problem import ThrowableProblem
    from .violation import Violation
_dynamic_imports: typing.Dict[str, str] = {
    "BadRequestErrorBody": ".bad_request_error_body",
    "ConstraintViolationProblem": ".constraint_violation_problem",
    "Event": ".event",
    "EventType": ".event_type",
    "ExecutingUser": ".executing_user",
    "ExecutingUserType": ".executing_user_type",
    "Metadata": ".metadata",
    "PageEvent": ".page_event",
    "PageableObject": ".pageable_object",
    "Problem": ".problem",
    "SortObject": ".sort_object",
    "ThrowableProblem": ".throwable_problem",
    "Violation": ".violation",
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
    "BadRequestErrorBody",
    "ConstraintViolationProblem",
    "Event",
    "EventType",
    "ExecutingUser",
    "ExecutingUserType",
    "Metadata",
    "PageEvent",
    "PageableObject",
    "Problem",
    "SortObject",
    "ThrowableProblem",
    "Violation",
]
