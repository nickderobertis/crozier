

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AmountInfo(UniversalBaseModel):
    """
    The details of the requested amount to transfer.
    """

    amount: typing.Optional[str] = pydantic.Field(default=None)
    """
    If the transfer is a withdrawal from an exchange, the actual amount that was requested to be transferred. Otherwise, the requested amount.
    """

    requested_amount: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="requestedAmount"),
        pydantic.Field(alias="requestedAmount", description="The amount requested by the user."),
    ] = None
    """
    The amount requested by the user.
    """

    net_amount: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="netAmount"),
        pydantic.Field(alias="netAmount", description="The net amount of the transaction, after fee deduction."),
    ] = None
    """
    The net amount of the transaction, after fee deduction.
    """

    amount_usd: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="amountUSD"),
        pydantic.Field(alias="amountUSD", description="The USD value of the requested amount."),
    ] = None
    """
    The USD value of the requested amount.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
