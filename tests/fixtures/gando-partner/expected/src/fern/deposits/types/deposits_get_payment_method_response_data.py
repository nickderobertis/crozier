

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class DepositsGetPaymentMethodResponseData(UniversalBaseModel):
    masked_pan: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="maskedPan"),
        pydantic.Field(alias="maskedPan", description="Masked card number (e.g. •••• 4242)"),
    ]
    """
    Masked card number (e.g. •••• 4242)
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    Card country ISO code
    """

    brand: typing.Optional[str] = pydantic.Field(default=None)
    """
    Card brand (visa, mastercard, etc.)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
