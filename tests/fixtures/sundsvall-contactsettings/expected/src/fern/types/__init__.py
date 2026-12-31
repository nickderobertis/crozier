



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .bad_request_error_body import BadRequestErrorBody
    from .constraint_violation_problem import ConstraintViolationProblem
    from .contact_channel import ContactChannel
    from .contact_method import ContactMethod
    from .contact_setting import ContactSetting
    from .delegate import Delegate
    from .filter import Filter
    from .find_delegates_parameters import FindDelegatesParameters
    from .multi_value_map_string_string import MultiValueMapStringString
    from .operator import Operator
    from .problem import Problem
    from .rule import Rule
    from .throwable_problem import ThrowableProblem
    from .violation import Violation
_dynamic_imports: typing.Dict[str, str] = {
    "BadRequestErrorBody": ".bad_request_error_body",
    "ConstraintViolationProblem": ".constraint_violation_problem",
    "ContactChannel": ".contact_channel",
    "ContactMethod": ".contact_method",
    "ContactSetting": ".contact_setting",
    "Delegate": ".delegate",
    "Filter": ".filter",
    "FindDelegatesParameters": ".find_delegates_parameters",
    "MultiValueMapStringString": ".multi_value_map_string_string",
    "Operator": ".operator",
    "Problem": ".problem",
    "Rule": ".rule",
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
    "ContactChannel",
    "ContactMethod",
    "ContactSetting",
    "Delegate",
    "Filter",
    "FindDelegatesParameters",
    "MultiValueMapStringString",
    "Operator",
    "Problem",
    "Rule",
    "ThrowableProblem",
    "Violation",
]
