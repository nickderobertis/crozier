

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OceanGeMoney(UniversalBaseModel):
    """
    A container proto to store prices for GE
    """

    amount_in_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="amountInMicros"),
        pydantic.Field(alias="amountInMicros", description="amount in micros. 1 is represented 1000000"),
    ] = None
    """
    amount in micros. 1 is represented 1000000
    """

    currency_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="currencyCode"),
        pydantic.Field(
            alias="currencyCode", description="The currency codes come from google3/i18n/identifiers/currencycode.h."
        ),
    ] = None
    """
    The currency codes come from google3/i18n/identifiers/currencycode.h.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
