

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .request_body_length_required_error_error import RequestBodyLengthRequiredErrorError


class RequestBodyLengthRequiredError(UniversalBaseModel):
    error: RequestBodyLengthRequiredErrorError
    max_bytes: typing_extensions.Annotated[int, FieldMetadata(alias="maxBytes"), pydantic.Field(alias="maxBytes")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
