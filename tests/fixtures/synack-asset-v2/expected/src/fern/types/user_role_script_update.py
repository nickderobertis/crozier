

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .checker_status import CheckerStatus


class UserRoleScriptUpdate(UniversalBaseModel):
    """
    Updatable properties of a script in context of a user role.
    """

    status: typing.Optional[CheckerStatus] = None
    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional text of error message. Server will unset this property when status is set to any value other than invalid.
    """

    image_capture_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imageCaptureUrl"),
        pydantic.Field(alias="imageCaptureUrl", description="Optional Url to image capture of the script execution."),
    ] = None
    """
    Optional Url to image capture of the script execution.
    """

    last_checked_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastCheckedAt"),
        pydantic.Field(alias="lastCheckedAt", description="The most recent date time the script was run."),
    ] = None
    """
    The most recent date time the script was run.
    """

    last_successful_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastSuccessfulAt"),
        pydantic.Field(
            alias="lastSuccessfulAt", description="The most recent date time the script was successfully run."
        ),
    ] = None
    """
    The most recent date time the script was successfully run.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
