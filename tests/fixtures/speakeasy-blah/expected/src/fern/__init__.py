



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        Attributes,
        Boss,
        Days,
        DeleteBody,
        EchoResponse,
        Employee,
        GlobalTestException,
        LocalTestException,
        NestedModelException,
        ParamFormat,
        Person,
        QueryParameter,
        ResponsewithEnum,
        ResponsewithEnumAttributes,
        ResponsewithEnumParamFormat,
        ResponsewithEnumType,
        ServerResponse,
        SuiteCode,
        Type,
        Validate,
    )
    from .errors import (
        BadRequestError,
        ForbiddenError,
        InternalServerError,
        MisdirectedRequestError,
        NotFoundError,
        NotImplementedError,
        PaymentRequiredError,
        PreconditionFailedError,
        RequestHeaderFieldsTooLargeError,
        UnauthorizedError,
    )
    from . import body_params, echo, error_codes, form_params, header, query_param, response_types
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .response_types import (
        GetStringEnumArrayRequestType,
        ReturnresponsewithenumsResponse,
        ReturnresponsewithenumsResponseAttributes,
        ReturnresponsewithenumsResponseParamFormat,
        ReturnresponsewithenumsResponseType,
    )
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "Attributes": ".types",
    "BadRequestError": ".errors",
    "Boss": ".types",
    "Days": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "DeleteBody": ".types",
    "EchoResponse": ".types",
    "Employee": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "GetStringEnumArrayRequestType": ".response_types",
    "GlobalTestException": ".types",
    "InternalServerError": ".errors",
    "LocalTestException": ".types",
    "MisdirectedRequestError": ".errors",
    "NestedModelException": ".types",
    "NotFoundError": ".errors",
    "NotImplementedError": ".errors",
    "ParamFormat": ".types",
    "PaymentRequiredError": ".errors",
    "Person": ".types",
    "PreconditionFailedError": ".errors",
    "QueryParameter": ".types",
    "RequestHeaderFieldsTooLargeError": ".errors",
    "ResponsewithEnum": ".types",
    "ResponsewithEnumAttributes": ".types",
    "ResponsewithEnumParamFormat": ".types",
    "ResponsewithEnumType": ".types",
    "ReturnresponsewithenumsResponse": ".response_types",
    "ReturnresponsewithenumsResponseAttributes": ".response_types",
    "ReturnresponsewithenumsResponseParamFormat": ".response_types",
    "ReturnresponsewithenumsResponseType": ".response_types",
    "ServerResponse": ".types",
    "SuiteCode": ".types",
    "Type": ".types",
    "UnauthorizedError": ".errors",
    "Validate": ".types",
    "__version__": ".version",
    "body_params": ".body_params",
    "echo": ".echo",
    "error_codes": ".error_codes",
    "form_params": ".form_params",
    "header": ".header",
    "query_param": ".query_param",
    "response_types": ".response_types",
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
    "Attributes",
    "BadRequestError",
    "Boss",
    "Days",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "DeleteBody",
    "EchoResponse",
    "Employee",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "GetStringEnumArrayRequestType",
    "GlobalTestException",
    "InternalServerError",
    "LocalTestException",
    "MisdirectedRequestError",
    "NestedModelException",
    "NotFoundError",
    "NotImplementedError",
    "ParamFormat",
    "PaymentRequiredError",
    "Person",
    "PreconditionFailedError",
    "QueryParameter",
    "RequestHeaderFieldsTooLargeError",
    "ResponsewithEnum",
    "ResponsewithEnumAttributes",
    "ResponsewithEnumParamFormat",
    "ResponsewithEnumType",
    "ReturnresponsewithenumsResponse",
    "ReturnresponsewithenumsResponseAttributes",
    "ReturnresponsewithenumsResponseParamFormat",
    "ReturnresponsewithenumsResponseType",
    "ServerResponse",
    "SuiteCode",
    "Type",
    "UnauthorizedError",
    "Validate",
    "__version__",
    "body_params",
    "echo",
    "error_codes",
    "form_params",
    "header",
    "query_param",
    "response_types",
]
