

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleTypeMoney(UniversalBaseModel):
    """
    Represents an amount of money with its currency type.
    """

    currency_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="currencyCode"),
        pydantic.Field(alias="currencyCode", description="The three-letter currency code defined in ISO 4217."),
    ] = None
    """
    The three-letter currency code defined in ISO 4217.
    """

    nanos: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of nano (10^-9) units of the amount. The value must be between -999,999,999 and +999,999,999 inclusive. If `units` is positive, `nanos` must be positive or zero. If `units` is zero, `nanos` can be positive, zero, or negative. If `units` is negative, `nanos` must be negative or zero. For example $-1.75 is represented as `units`=-1 and `nanos`=-750,000,000.
    """

    units: typing.Optional[str] = pydantic.Field(default=None)
    """
    The whole units of the amount. For example if `currencyCode` is `"USD"`, then 1 unit is one US dollar.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
