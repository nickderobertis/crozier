

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductAssetBackedProductsItemOwnershipTransferSaleAgreementExecution(enum.StrEnum):
    """
    Specifies when the sale contract is executed.
    """

    AT_LEASE_COMPLETION = "AtLeaseCompletion"
    CUSTOMER_REQUEST_POST_LEASE = "CustomerRequestPostLease"

    def visit(
        self,
        at_lease_completion: typing.Callable[[], T_Result],
        customer_request_post_lease: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeProductAssetBackedProductsItemOwnershipTransferSaleAgreementExecution.AT_LEASE_COMPLETION:
            return at_lease_completion()
        if self is AeProductAssetBackedProductsItemOwnershipTransferSaleAgreementExecution.CUSTOMER_REQUEST_POST_LEASE:
            return customer_request_post_lease()
