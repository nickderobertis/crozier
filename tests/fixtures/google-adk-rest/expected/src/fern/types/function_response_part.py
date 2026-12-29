

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .function_response_blob import FunctionResponseBlob
from .function_response_file_data import FunctionResponseFileData


class FunctionResponsePart(UniversalBaseModel):
    """
    A datatype containing media that is part of a `FunctionResponse` message.

    A `FunctionResponsePart` consists of data which has an associated datatype. A
    `FunctionResponsePart` can only contain one of the accepted types in
    `FunctionResponsePart.data`. A `FunctionResponsePart` must have a fixed IANA
    MIME type identifying the type and subtype of the media if the `inline_data`
    field is filled with raw bytes.
    """

    inline_data: typing_extensions.Annotated[
        typing.Optional[FunctionResponseBlob],
        FieldMetadata(alias="inlineData"),
        pydantic.Field(alias="inlineData", description="Inline media bytes."),
    ] = None
    """
    Inline media bytes.
    """

    file_data: typing_extensions.Annotated[
        typing.Optional[FunctionResponseFileData],
        FieldMetadata(alias="fileData"),
        pydantic.Field(alias="fileData", description="URI based data. This field is not supported in Gemini API."),
    ] = None
    """
    URI based data. This field is not supported in Gemini API.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
