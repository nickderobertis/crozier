

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .active_or_historic_currency_code1 import ActiveOrHistoricCurrencyCode1


class AeProductDepositRatesRateDetailsItemTier(UniversalBaseModel):
    """
    Applicable when a rate applies to a balance tier or band.
    """

    min_balance: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="MinBalance"),
        pydantic.Field(alias="MinBalance", description="The minimum tier or band balance."),
    ] = None
    """
    The minimum tier or band balance.
    """

    max_balance: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="MaxBalance"),
        pydantic.Field(alias="MaxBalance", description="The maximum tier or band balance."),
    ] = None
    """
    The maximum tier or band balance.
    """

    currency: typing_extensions.Annotated[
        typing.Optional[ActiveOrHistoricCurrencyCode1],
        FieldMetadata(alias="Currency"),
        pydantic.Field(alias="Currency"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
