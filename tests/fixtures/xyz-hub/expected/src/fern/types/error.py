

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Error(UniversalBaseModel):
    """
    The response send when the request failed. This response may be send for certain HTTP error codes like 403 Forbidden or 502 Bad Gateway and should hold more details about the error reason.
    """

    stream_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="streamId"),
        pydantic.Field(
            alias="streamId",
            description="A unique identifier of the request. This identifier should be provided when reporting errors. Its used to track requests through the XYZ platform.",
        ),
    ] = None
    """
    A unique identifier of the request. This identifier should be provided when reporting errors. Its used to track requests through the XYZ platform.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of the error. Defaults to 'ErrorResponse'.
    """

    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    The error summary.
    """

    error_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errorMessage"),
        pydantic.Field(
            alias="errorMessage",
            description="A human readable message in English that should provide a more detailed description of the error reason.",
        ),
    ] = None
    """
    A human readable message in English that should provide a more detailed description of the error reason.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
