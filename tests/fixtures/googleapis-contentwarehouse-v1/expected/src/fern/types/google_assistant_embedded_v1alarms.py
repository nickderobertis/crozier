

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_assistant_embedded_v1alarm import GoogleAssistantEmbeddedV1Alarm
from .google_assistant_embedded_v1alarms_state_fetch_error import GoogleAssistantEmbeddedV1AlarmsStateFetchError


class GoogleAssistantEmbeddedV1Alarms(UniversalBaseModel):
    """
    Contains information about on-device alarms for devices that support alarms.
    """

    alarms: typing.Optional[typing.List[GoogleAssistantEmbeddedV1Alarm]] = pydantic.Field(default=None)
    """
    Information about all on-device alarms.
    """

    snooze_duration: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="snoozeDuration"),
        pydantic.Field(
            alias="snoozeDuration",
            description="The amount of time for which alarms should be snoozed. If not specified, the productivity vertical applies a default snooze duration, which may be seen here: http://google3/assistant/verticals/productivity/utils/alarm_utils.cc;l=2734;rcl=415933085",
        ),
    ] = None
    """
    The amount of time for which alarms should be snoozed. If not specified, the productivity vertical applies a default snooze duration, which may be seen here: http://google3/assistant/verticals/productivity/utils/alarm_utils.cc;l=2734;rcl=415933085
    """

    state_fetch_error: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantEmbeddedV1AlarmsStateFetchError],
        FieldMetadata(alias="stateFetchError"),
        pydantic.Field(
            alias="stateFetchError",
            description="Indicates if an error occurred while fetching alarm state. If this value is missing, it can be assumed that the state fetch was successful.",
        ),
    ] = None
    """
    Indicates if an error occurred while fetching alarm state. If this value is missing, it can be assumed that the state fetch was successful.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
