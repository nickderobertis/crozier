

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsMediaCost(UniversalBaseModel):
    """
    Represents a localized price. Next ID: 3
    """

    currency_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="currencyCode"),
        pydantic.Field(
            alias="currencyCode",
            description="Contains the standard code for the given type of currency. The value must represent a valid i18n_identifiers::CurrencyCode.",
        ),
    ] = None
    """
    Contains the standard code for the given type of currency. The value must represent a valid i18n_identifiers::CurrencyCode.
    """

    price: typing.Optional[float] = pydantic.Field(default=None)
    """
    Contains the price in a particular currency.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
