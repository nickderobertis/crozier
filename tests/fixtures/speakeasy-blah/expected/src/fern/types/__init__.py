



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .attributes import Attributes
    from .boss import Boss
    from .days import Days
    from .delete_body import DeleteBody
    from .echo_response import EchoResponse
    from .employee import Employee
    from .global_test_exception import GlobalTestException
    from .local_test_exception import LocalTestException
    from .nested_model_exception import NestedModelException
    from .param_format import ParamFormat
    from .person import Person
    from .query_parameter import QueryParameter
    from .responsewith_enum import ResponsewithEnum
    from .responsewith_enum_attributes import ResponsewithEnumAttributes
    from .responsewith_enum_param_format import ResponsewithEnumParamFormat
    from .responsewith_enum_type import ResponsewithEnumType
    from .server_response import ServerResponse
    from .suite_code import SuiteCode
    from .type import Type
    from .validate import Validate
_dynamic_imports: typing.Dict[str, str] = {
    "Attributes": ".attributes",
    "Boss": ".boss",
    "Days": ".days",
    "DeleteBody": ".delete_body",
    "EchoResponse": ".echo_response",
    "Employee": ".employee",
    "GlobalTestException": ".global_test_exception",
    "LocalTestException": ".local_test_exception",
    "NestedModelException": ".nested_model_exception",
    "ParamFormat": ".param_format",
    "Person": ".person",
    "QueryParameter": ".query_parameter",
    "ResponsewithEnum": ".responsewith_enum",
    "ResponsewithEnumAttributes": ".responsewith_enum_attributes",
    "ResponsewithEnumParamFormat": ".responsewith_enum_param_format",
    "ResponsewithEnumType": ".responsewith_enum_type",
    "ServerResponse": ".server_response",
    "SuiteCode": ".suite_code",
    "Type": ".type",
    "Validate": ".validate",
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
    "Attributes",
    "Boss",
    "Days",
    "DeleteBody",
    "EchoResponse",
    "Employee",
    "GlobalTestException",
    "LocalTestException",
    "NestedModelException",
    "ParamFormat",
    "Person",
    "QueryParameter",
    "ResponsewithEnum",
    "ResponsewithEnumAttributes",
    "ResponsewithEnumParamFormat",
    "ResponsewithEnumType",
    "ServerResponse",
    "SuiteCode",
    "Type",
    "Validate",
]
