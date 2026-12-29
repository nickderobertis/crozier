

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .error_details import ErrorDetails


class SpringErrorResponse(UniversalBaseModel):
    timestamp: str
    http_status: typing_extensions.Annotated[int, FieldMetadata(alias="httpStatus"), pydantic.Field(alias="httpStatus")]
    error: str
    error_details: typing_extensions.Annotated[
        typing.Optional[typing.List[ErrorDetails]],
        FieldMetadata(alias="errorDetails"),
        pydantic.Field(alias="errorDetails"),
    ] = None
    message: str
    path: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
