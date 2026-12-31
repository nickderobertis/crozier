

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .maximum_cards_exceeded_error_embedded import MaximumCardsExceededErrorEmbedded


class MaximumCardsExceededError(UniversalBaseModel):
    """
    Error returned when a customer has exceeded the maximum number of debit card funding sources
    """

    code: str
    message: str
    embedded: typing_extensions.Annotated[
        MaximumCardsExceededErrorEmbedded, FieldMetadata(alias="_embedded"), pydantic.Field(alias="_embedded")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
