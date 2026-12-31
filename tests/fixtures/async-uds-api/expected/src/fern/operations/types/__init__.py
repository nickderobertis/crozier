



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_operation_cashier import CreateOperationCashier
    from .create_operation_participant import CreateOperationParticipant
    from .create_operation_receipt import CreateOperationReceipt
    from .create_voucher_cashier import CreateVoucherCashier
    from .create_voucher_receipt import CreateVoucherReceipt
    from .get_operations_response import GetOperationsResponse
    from .post_operations_reward_response import PostOperationsRewardResponse
    from .purchase_calc_request_participant import PurchaseCalcRequestParticipant
    from .purchase_calc_request_receipt import PurchaseCalcRequestReceipt
_dynamic_imports: typing.Dict[str, str] = {
    "CreateOperationCashier": ".create_operation_cashier",
    "CreateOperationParticipant": ".create_operation_participant",
    "CreateOperationReceipt": ".create_operation_receipt",
    "CreateVoucherCashier": ".create_voucher_cashier",
    "CreateVoucherReceipt": ".create_voucher_receipt",
    "GetOperationsResponse": ".get_operations_response",
    "PostOperationsRewardResponse": ".post_operations_reward_response",
    "PurchaseCalcRequestParticipant": ".purchase_calc_request_participant",
    "PurchaseCalcRequestReceipt": ".purchase_calc_request_receipt",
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
    "CreateOperationCashier",
    "CreateOperationParticipant",
    "CreateOperationReceipt",
    "CreateVoucherCashier",
    "CreateVoucherReceipt",
    "GetOperationsResponse",
    "PostOperationsRewardResponse",
    "PurchaseCalcRequestParticipant",
    "PurchaseCalcRequestReceipt",
]
