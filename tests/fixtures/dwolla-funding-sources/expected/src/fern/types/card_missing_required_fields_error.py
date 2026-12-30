

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .card_missing_required_fields_error_embedded import CardMissingRequiredFieldsErrorEmbedded


class CardMissingRequiredFieldsError(UniversalBaseModel):
    """
    Error returned when required fields are missing when creating an Exchange or a debit card funding source
    """

    code: str
    message: str
    embedded: typing_extensions.Annotated[
        CardMissingRequiredFieldsErrorEmbedded, FieldMetadata(alias="_embedded"), pydantic.Field(alias="_embedded")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
