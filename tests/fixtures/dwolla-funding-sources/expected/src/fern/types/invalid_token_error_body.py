

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .invalid_token_error_body_embedded import InvalidTokenErrorBodyEmbedded


class InvalidTokenErrorBody(UniversalBaseModel):
    """
    Error returned when creating an Exchange with an invalid token, or when the card data is invalid
    """

    code: str
    message: str
    embedded: typing_extensions.Annotated[
        InvalidTokenErrorBodyEmbedded, FieldMetadata(alias="_embedded"), pydantic.Field(alias="_embedded")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
