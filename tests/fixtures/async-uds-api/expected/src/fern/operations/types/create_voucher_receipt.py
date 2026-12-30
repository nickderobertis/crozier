

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class CreateVoucherReceipt(UniversalBaseModel):
    """
    Receipt information.
    """

    total: float = pydantic.Field()
    """
    Total receipt amount (in currency units).
    """

    number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Receipt number.
    """

    skip_loyalty_total: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="skipLoyaltyTotal"),
        pydantic.Field(
            alias="skipLoyaltyTotal",
            description="A part of the bill amount for which cashback is not credited and to which the discount does not apply (in currency units).",
        ),
    ] = None
    """
    A part of the bill amount for which cashback is not credited and to which the discount does not apply (in currency units).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
