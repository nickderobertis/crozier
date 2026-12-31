



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .bad_request_error_body import BadRequestErrorBody
    from .constraint_violation_problem import ConstraintViolationProblem
    from .page_scheduled_billing import PageScheduledBilling
    from .pageable_object import PageableObject
    from .problem import Problem
    from .scb_kpi_response import ScbKpiResponse
    from .scb_kpi_response_base_year import ScbKpiResponseBaseYear
    from .scheduled_billing import ScheduledBilling
    from .scheduled_billing_invoiced_in import ScheduledBillingInvoicedIn
    from .scheduled_billing_source import ScheduledBillingSource
    from .sort_object import SortObject
    from .throwable_problem import ThrowableProblem
    from .violation import Violation
_dynamic_imports: typing.Dict[str, str] = {
    "BadRequestErrorBody": ".bad_request_error_body",
    "ConstraintViolationProblem": ".constraint_violation_problem",
    "PageScheduledBilling": ".page_scheduled_billing",
    "PageableObject": ".pageable_object",
    "Problem": ".problem",
    "ScbKpiResponse": ".scb_kpi_response",
    "ScbKpiResponseBaseYear": ".scb_kpi_response_base_year",
    "ScheduledBilling": ".scheduled_billing",
    "ScheduledBillingInvoicedIn": ".scheduled_billing_invoiced_in",
    "ScheduledBillingSource": ".scheduled_billing_source",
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
]
