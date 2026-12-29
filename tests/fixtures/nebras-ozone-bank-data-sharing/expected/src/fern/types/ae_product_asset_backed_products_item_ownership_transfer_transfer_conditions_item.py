

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductAssetBackedProductsItemOwnershipTransferTransferConditionsItem(enum.StrEnum):
    ALL_LEASE_PAYMENTS_COMPLETED = "AllLeasePaymentsCompleted"
    CUSTOMER_REQUEST_REQUIRED = "CustomerRequestRequired"
    SALE_AGREEMENT_EXECUTED = "SaleAgreementExecuted"
    ALL_BUYOUTS_COMPLETED = "AllBuyoutsCompleted"
    INDEPENDENT_SALE_CONTRACT_SIGNED = "IndependentSaleContractSigned"

    def visit(
        self,
        all_lease_payments_completed: typing.Callable[[], T_Result],
        customer_request_required: typing.Callable[[], T_Result],
        sale_agreement_executed: typing.Callable[[], T_Result],
        all_buyouts_completed: typing.Callable[[], T_Result],
        independent_sale_contract_signed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeProductAssetBackedProductsItemOwnershipTransferTransferConditionsItem.ALL_LEASE_PAYMENTS_COMPLETED:
            return all_lease_payments_completed()
        if self is AeProductAssetBackedProductsItemOwnershipTransferTransferConditionsItem.CUSTOMER_REQUEST_REQUIRED:
            return customer_request_required()
        if self is AeProductAssetBackedProductsItemOwnershipTransferTransferConditionsItem.SALE_AGREEMENT_EXECUTED:
            return sale_agreement_executed()
        if self is AeProductAssetBackedProductsItemOwnershipTransferTransferConditionsItem.ALL_BUYOUTS_COMPLETED:
            return all_buyouts_completed()
        if (
            self
            is AeProductAssetBackedProductsItemOwnershipTransferTransferConditionsItem.INDEPENDENT_SALE_CONTRACT_SIGNED
        ):
            return independent_sale_contract_signed()
