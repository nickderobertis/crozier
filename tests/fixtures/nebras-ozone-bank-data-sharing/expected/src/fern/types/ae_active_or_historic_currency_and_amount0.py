

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .active_or_historic_currency_code1 import ActiveOrHistoricCurrencyCode1


class AeActiveOrHistoricCurrencyAndAmount0(UniversalBaseModel):
    """
    A given amount value and currency
    """

    amount: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="Amount"),
        pydantic.Field(
            alias="Amount",
            description="A number of monetary units specified in an active currency where the unit of currency is explicit and compliant with ISO 4217.",
        ),
    ]
    """
    A number of monetary units specified in an active currency where the unit of currency is explicit and compliant with ISO 4217.
    """

    currency: typing_extensions.Annotated[
        ActiveOrHistoricCurrencyCode1, FieldMetadata(alias="Currency"), pydantic.Field(alias="Currency")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
