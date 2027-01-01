

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PaymentMethodEnum(enum.StrEnum):
    """
    * `CHARGEBEE` - Chargebee
    * `XERO` - Xero
    * `AWS_MARKETPLACE` - AWS Marketplace
    """

    CHARGEBEE = "CHARGEBEE"
    XERO = "XERO"
    AWS_MARKETPLACE = "AWS_MARKETPLACE"

    def visit(
        self,
        chargebee: typing.Callable[[], T_Result],
        xero: typing.Callable[[], T_Result],
        aws_marketplace: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PaymentMethodEnum.CHARGEBEE:
            return chargebee()
        if self is PaymentMethodEnum.XERO:
            return xero()
        if self is PaymentMethodEnum.AWS_MARKETPLACE:
            return aws_marketplace()
