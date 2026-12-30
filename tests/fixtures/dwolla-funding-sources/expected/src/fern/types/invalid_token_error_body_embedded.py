

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invalid_token_error_body_embedded_errors_item import InvalidTokenErrorBodyEmbeddedErrorsItem


class InvalidTokenErrorBodyEmbedded(UniversalBaseModel):
    errors: typing.List[InvalidTokenErrorBodyEmbeddedErrorsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
