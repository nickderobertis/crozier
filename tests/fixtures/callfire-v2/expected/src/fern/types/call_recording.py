

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .call_recording_state import CallRecordingState


class CallRecording(UniversalBaseModel):
    """
    Represents a recording of a voice call
    """

    call_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="callId"),
        pydantic.Field(alias="callId", description="An id of a call action"),
    ] = None
    """
    An id of a call action
    """

    campaign_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="campaignId"),
        pydantic.Field(
            alias="campaignId", description="Contains broadcast id if call was sent as a part of voice broadcast"
        ),
    ] = None
    """
    Contains broadcast id if call was sent as a part of voice broadcast
    """

    created: typing.Optional[int] = pydantic.Field(default=None)
    """
    The time when the given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT
    """

    hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique string hash identifier of a recording
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An id of a call recording
    """

    length_in_bytes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lengthInBytes"),
        pydantic.Field(alias="lengthInBytes", description="A size of a recording file in bytes"),
    ] = None
    """
    A size of a recording file in bytes
    """

    length_in_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lengthInSeconds"),
        pydantic.Field(alias="lengthInSeconds", description="Duration of a recording in seconds"),
    ] = None
    """
    Duration of a recording in seconds
    """

    mp3url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mp3Url"),
        pydantic.Field(alias="mp3Url", description="A public URL of a call recording"),
    ] = None
    """
    A public URL of a call recording
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A name of a recording
    """

    state: typing.Optional[CallRecordingState] = pydantic.Field(default=None)
    """
    Current state of a recording, available values: RECORDING - recording is in progress, READY - recording is ready, ERROR - error has occurred and recording can be broken
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
