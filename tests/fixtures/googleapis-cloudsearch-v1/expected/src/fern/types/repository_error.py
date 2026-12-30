

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_error_type import RepositoryErrorType


class RepositoryError(UniversalBaseModel):
    """
    Errors when the connector is communicating to the source repository.
    """

    error_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errorMessage"),
        pydantic.Field(
            alias="errorMessage",
            description="Message that describes the error. The maximum allowable length of the message is 8192 characters.",
        ),
    ] = None
    """
    Message that describes the error. The maximum allowable length of the message is 8192 characters.
    """

    http_status_code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="httpStatusCode"),
        pydantic.Field(alias="httpStatusCode", description="Error codes. Matches the definition of HTTP status codes."),
    ] = None
    """
    Error codes. Matches the definition of HTTP status codes.
    """

    type: typing.Optional[RepositoryErrorType] = pydantic.Field(default=None)
    """
    The type of error.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
