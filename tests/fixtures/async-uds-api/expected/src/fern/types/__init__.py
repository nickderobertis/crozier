



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .action import Action
    from .action_state import ActionState
    from .branch_info import BranchInfo
    from .cashier_info import CashierInfo
    from .company_settings import CompanySettings
    from .company_settings_base_discount_policy import CompanySettingsBaseDiscountPolicy
    from .customer import Customer
    from .customer_detail import CustomerDetail
    from .customer_short_info import CustomerShortInfo
    from .delivery import Delivery
    from .delivery_case import DeliveryCase
    from .delivery_type import DeliveryType, DeliveryType_Delivery, DeliveryType_Pickup
    from .delivery_types import DeliveryTypes
    from .error_code import ErrorCode
    from .gender import Gender
    from .general_error import GeneralError
    from .goods_category_type import GoodsCategoryType
    from .goods_data import GoodsData, GoodsData_Category, GoodsData_Item, GoodsData_VaryingItem
    from .goods_detailed import GoodsDetailed
    from .goods_info_type import GoodsInfoType
    from .goods_inventory import GoodsInventory
    from .goods_item_type import GoodsItemType
    from .goods_item_type_offer import GoodsItemTypeOffer
    from .goods_item_type_payment_subject import GoodsItemTypePaymentSubject
    from .goods_item_type_vat_code import GoodsItemTypeVatCode
    from .goods_measurement import GoodsMeasurement
    from .goods_offer import GoodsOffer
    from .goods_order_detailed import GoodsOrderDetailed
    from .goods_order_item import GoodsOrderItem
    from .goods_order_item_new import GoodsOrderItemNew
    from .goods_order_item_type import GoodsOrderItemType
    from .goods_order_item_update import GoodsOrderItemUpdate
    from .goods_order_state import GoodsOrderState
    from .goods_order_update_status import GoodsOrderUpdateStatus
    from .goods_photos import GoodsPhotos
    from .goods_type import GoodsType
    from .goods_variant_type import GoodsVariantType
    from .goods_variant_type_offer import GoodsVariantTypeOffer
    from .goods_varying_item_type import GoodsVaryingItemType
    from .goods_varying_item_type_payment_subject import GoodsVaryingItemTypePaymentSubject
    from .goods_varying_item_type_vat_code import GoodsVaryingItemTypeVatCode
    from .loyalty_program_settings import LoyaltyProgramSettings
    from .membership_tier import MembershipTier
    from .membership_tier_conditions import MembershipTierConditions
    from .membership_tier_conditions_effective_invited_count import MembershipTierConditionsEffectiveInvitedCount
    from .membership_tier_conditions_total_cash_spent import MembershipTierConditionsTotalCashSpent
    from .online_payment import OnlinePayment
    from .online_payment_payment_provider import OnlinePaymentPaymentProvider
    from .operation import Operation, Operation_Purchase
    from .operation_branch import OperationBranch
    from .operation_cashier import OperationCashier
    from .operation_customer import OperationCustomer
    from .operation_origin import OperationOrigin
    from .participant import Participant
    from .participant_short_info import ParticipantShortInfo
    from .payment_method import PaymentMethod
    from .payment_method_type import PaymentMethodType
    from .payment_subject import PaymentSubject
    from .pickup import Pickup
    from .purchase_calc import PurchaseCalc
    from .purchase_calc_extras import PurchaseCalcExtras
    from .purchase_calc_response import PurchaseCalcResponse
    from .purchase_operation import PurchaseOperation
    from .purchase_token_action import PurchaseTokenAction
    from .receiver_info import ReceiverInfo
    from .reference import Reference
    from .tag_id import TagId
    from .tag_model import TagModel
    from .tax_system_code import TaxSystemCode
    from .vat_code import VatCode
    from .voucher_info import VoucherInfo
_dynamic_imports: typing.Dict[str, str] = {
    "Action": ".action",
    "ActionState": ".action_state",
    "BranchInfo": ".branch_info",
    "CashierInfo": ".cashier_info",
    "CompanySettings": ".company_settings",
    "CompanySettingsBaseDiscountPolicy": ".company_settings_base_discount_policy",
    "Customer": ".customer",
    "CustomerDetail": ".customer_detail",
    "CustomerShortInfo": ".customer_short_info",
    "Delivery": ".delivery",
    "DeliveryCase": ".delivery_case",
    "DeliveryType": ".delivery_type",
    "DeliveryType_Delivery": ".delivery_type",
    "DeliveryType_Pickup": ".delivery_type",
    "DeliveryTypes": ".delivery_types",
    "ErrorCode": ".error_code",
    "Gender": ".gender",
    "GeneralError": ".general_error",
    "GoodsCategoryType": ".goods_category_type",
    "GoodsData": ".goods_data",
    "GoodsData_Category": ".goods_data",
    "GoodsData_Item": ".goods_data",
    "GoodsData_VaryingItem": ".goods_data",
    "GoodsDetailed": ".goods_detailed",
    "GoodsInfoType": ".goods_info_type",
    "GoodsInventory": ".goods_inventory",
    "GoodsItemType": ".goods_item_type",
    "GoodsItemTypeOffer": ".goods_item_type_offer",
    "GoodsItemTypePaymentSubject": ".goods_item_type_payment_subject",
    "GoodsItemTypeVatCode": ".goods_item_type_vat_code",
    "GoodsMeasurement": ".goods_measurement",
    "GoodsOffer": ".goods_offer",
    "GoodsOrderDetailed": ".goods_order_detailed",
    "GoodsOrderItem": ".goods_order_item",
    "GoodsOrderItemNew": ".goods_order_item_new",
    "GoodsOrderItemType": ".goods_order_item_type",
    "GoodsOrderItemUpdate": ".goods_order_item_update",
    "GoodsOrderState": ".goods_order_state",
    "GoodsOrderUpdateStatus": ".goods_order_update_status",
    "GoodsPhotos": ".goods_photos",
    "GoodsType": ".goods_type",
    "GoodsVariantType": ".goods_variant_type",
    "GoodsVariantTypeOffer": ".goods_variant_type_offer",
    "GoodsVaryingItemType": ".goods_varying_item_type",
    "GoodsVaryingItemTypePaymentSubject": ".goods_varying_item_type_payment_subject",
    "GoodsVaryingItemTypeVatCode": ".goods_varying_item_type_vat_code",
    "LoyaltyProgramSettings": ".loyalty_program_settings",
    "MembershipTier": ".membership_tier",
    "MembershipTierConditions": ".membership_tier_conditions",
    "MembershipTierConditionsEffectiveInvitedCount": ".membership_tier_conditions_effective_invited_count",
    "MembershipTierConditionsTotalCashSpent": ".membership_tier_conditions_total_cash_spent",
    "OnlinePayment": ".online_payment",
    "OnlinePaymentPaymentProvider": ".online_payment_payment_provider",
    "Operation": ".operation",
    "OperationBranch": ".operation_branch",
    "OperationCashier": ".operation_cashier",
    "OperationCustomer": ".operation_customer",
    "OperationOrigin": ".operation_origin",
    "Operation_Purchase": ".operation",
    "Participant": ".participant",
    "ParticipantShortInfo": ".participant_short_info",
    "PaymentMethod": ".payment_method",
    "PaymentMethodType": ".payment_method_type",
    "PaymentSubject": ".payment_subject",
    "Pickup": ".pickup",
    "PurchaseCalc": ".purchase_calc",
    "PurchaseCalcExtras": ".purchase_calc_extras",
    "PurchaseCalcResponse": ".purchase_calc_response",
    "PurchaseOperation": ".purchase_operation",
    "PurchaseTokenAction": ".purchase_token_action",
    "ReceiverInfo": ".receiver_info",
    "Reference": ".reference",
    "TagId": ".tag_id",
    "TagModel": ".tag_model",
    "TaxSystemCode": ".tax_system_code",
    "VatCode": ".vat_code",
    "VoucherInfo": ".voucher_info",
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
    "Action",
    "ActionState",
    "BranchInfo",
    "CashierInfo",
    "CompanySettings",
    "CompanySettingsBaseDiscountPolicy",
    "Customer",
    "CustomerDetail",
    "CustomerShortInfo",
    "Delivery",
    "DeliveryCase",
    "DeliveryType",
    "DeliveryType_Delivery",
    "DeliveryType_Pickup",
    "DeliveryTypes",
    "ErrorCode",
    "Gender",
    "GeneralError",
    "GoodsCategoryType",
    "GoodsData",
    "GoodsData_Category",
    "GoodsData_Item",
    "GoodsData_VaryingItem",
    "GoodsDetailed",
    "GoodsInfoType",
    "GoodsInventory",
    "GoodsItemType",
    "GoodsItemTypeOffer",
    "GoodsItemTypePaymentSubject",
    "GoodsItemTypeVatCode",
    "GoodsMeasurement",
    "GoodsOffer",
    "GoodsOrderDetailed",
    "GoodsOrderItem",
    "GoodsOrderItemNew",
    "GoodsOrderItemType",
    "GoodsOrderItemUpdate",
    "GoodsOrderState",
    "GoodsOrderUpdateStatus",
    "GoodsPhotos",
    "GoodsType",
    "GoodsVariantType",
    "GoodsVariantTypeOffer",
    "GoodsVaryingItemType",
    "GoodsVaryingItemTypePaymentSubject",
    "GoodsVaryingItemTypeVatCode",
    "LoyaltyProgramSettings",
    "MembershipTier",
    "MembershipTierConditions",
    "MembershipTierConditionsEffectiveInvitedCount",
    "MembershipTierConditionsTotalCashSpent",
    "OnlinePayment",
    "OnlinePaymentPaymentProvider",
    "Operation",
    "OperationBranch",
    "OperationCashier",
    "OperationCustomer",
    "OperationOrigin",
    "Operation_Purchase",
    "Participant",
    "ParticipantShortInfo",
    "PaymentMethod",
    "PaymentMethodType",
    "PaymentSubject",
    "Pickup",
    "PurchaseCalc",
    "PurchaseCalcExtras",
    "PurchaseCalcResponse",
    "PurchaseOperation",
    "PurchaseTokenAction",
    "ReceiverInfo",
    "Reference",
    "TagId",
    "TagModel",
    "TaxSystemCode",
    "VatCode",
    "VoucherInfo",
]
