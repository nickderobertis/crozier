



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        BadRequestErrorBody,
        ConstraintViolationProblem,
        PageScheduledBilling,
        PageableObject,
        Problem,
        ScbKpiResponse,
        ScbKpiResponseBaseYear,
        ScheduledBilling,
        ScheduledBillingInvoicedIn,
        ScheduledBillingSource,
        SortObject,
        ThrowableProblem,
        Violation,
    )
    from .errors import BadGatewayError, BadRequestError, InternalServerError, NotFoundError
    from . import api, billing_data_collector, counterpart, scb_kpi
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .billing_data_collector import (
        EventRequestEventType,
        GetScheduledBillingExternalIdRequestSource,
        HandleEventRequestSource,
    )
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .scb_kpi import GetKpiRequestBaseYear
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadGatewayError": ".errors",
    "BadRequestError": ".errors",
    "BadRequestErrorBody": ".types",
    "ConstraintViolationProblem": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "EventRequestEventType": ".billing_data_collector",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "GetKpiRequestBaseYear": ".scb_kpi",
    "GetScheduledBillingExternalIdRequestSource": ".billing_data_collector",
    "HandleEventRequestSource": ".billing_data_collector",
    "InternalServerError": ".errors",
    "NotFoundError": ".errors",
    "PageScheduledBilling": ".types",
    "PageableObject": ".types",
    "Problem": ".types",
    "ScbKpiResponse": ".types",
    "ScbKpiResponseBaseYear": ".types",
    "ScheduledBilling": ".types",
    "ScheduledBillingInvoicedIn": ".types",
    "ScheduledBillingSource": ".types",
    "SortObject": ".types",
    "ThrowableProblem": ".types",
    "Violation": ".types",
    "__version__": ".version",
    "api": ".api",
    "billing_data_collector": ".billing_data_collector",
    "counterpart": ".counterpart",
    "scb_kpi": ".scb_kpi",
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
    "BadGatewayError",
    "BadRequestError",
    "BadRequestErrorBody",
    "ConstraintViolationProblem",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "EventRequestEventType",
    "FernApi",
    "FernApiEnvironment",
    "GetKpiRequestBaseYear",
    "GetScheduledBillingExternalIdRequestSource",
    "HandleEventRequestSource",
    "InternalServerError",
    "NotFoundError",
    "PageScheduledBilling",
    "PageableObject",
    "Problem",
    "ScbKpiResponse",
    "ScbKpiResponseBaseYear",
    "ScheduledBilling",
    "ScheduledBillingInvoicedIn",
    "ScheduledBillingSource",
    "SortObject",
    "ThrowableProblem",
    "Violation",
    "__version__",
    "api",
    "billing_data_collector",
    "counterpart",
    "scb_kpi",
]
