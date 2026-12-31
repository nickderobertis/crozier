

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .unsupported_card_country_error_embedded import UnsupportedCardCountryErrorEmbedded


class UnsupportedCardCountryError(UniversalBaseModel):
    """
    Error returned when attempting to create a debit card funding source from an unsupported country
    """

    code: str
    message: str
    embedded: typing_extensions.Annotated[
        UnsupportedCardCountryErrorEmbedded, FieldMetadata(alias="_embedded"), pydantic.Field(alias="_embedded")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
