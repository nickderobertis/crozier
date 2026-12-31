

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .error_response_details_item import ErrorResponseDetailsItem


class ErrorResponse(UniversalBaseModel):
    success: bool
    message: str
    status_code: typing_extensions.Annotated[int, FieldMetadata(alias="statusCode"), pydantic.Field(alias="statusCode")]
    details: typing.Optional[typing.List[ErrorResponseDetailsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
