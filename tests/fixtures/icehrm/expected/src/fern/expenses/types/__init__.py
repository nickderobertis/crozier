



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_expense_categories_response import GetExpenseCategoriesResponse
    from .get_expense_payment_methods_response import GetExpensePaymentMethodsResponse
    from .get_expenses_response import GetExpensesResponse
    from .post_expenses_file_upload_response import PostExpensesFileUploadResponse
_dynamic_imports: typing.Dict[str, str] = {
    "GetExpenseCategoriesResponse": ".get_expense_categories_response",
    "GetExpensePaymentMethodsResponse": ".get_expense_payment_methods_response",
    "GetExpensesResponse": ".get_expenses_response",
    "PostExpensesFileUploadResponse": ".post_expenses_file_upload_response",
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
    "GetExpenseCategoriesResponse",
    "GetExpensePaymentMethodsResponse",
    "GetExpensesResponse",
    "PostExpensesFileUploadResponse",
]
