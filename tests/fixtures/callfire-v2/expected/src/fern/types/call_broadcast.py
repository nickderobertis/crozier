

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .call_broadcast_answering_machine_config import CallBroadcastAnsweringMachineConfig
from .call_broadcast_sounds import CallBroadcastSounds
from .call_broadcast_status import CallBroadcastStatus
from .local_time_restriction import LocalTimeRestriction
from .recipient import Recipient
from .retry_config import RetryConfig
from .schedule import Schedule


class CallBroadcast(UniversalBaseModel):
    """
    Call broadcast can be used to send out a voice message to a group of numbers. It supports IVR scripting, scheduling, retry logic, playing pre-recorded sounds, answering machine detection
    """

    answering_machine_config: typing_extensions.Annotated[
        typing.Optional[CallBroadcastAnsweringMachineConfig],
        FieldMetadata(alias="answeringMachineConfig"),
        pydantic.Field(
            alias="answeringMachineConfig",
            description="Specifies which action should be taken if answering machine was detected, default value: AM_AND_LIVE. Available values: AM_ONLY - run AMD (Answering Machine Detection), hang up if LA (Live Answer); AM_AND_LIVE - run AMD, play separate live vs. machine sound; LIVE_WITH_AMD, run AMD, hang up if machine answers; LIVE_IMMEDIATE - no AMD, play live sound immediately",
        ),
    ] = None
    """
    Specifies which action should be taken if answering machine was detected, default value: AM_AND_LIVE. Available values: AM_ONLY - run AMD (Answering Machine Detection), hang up if LA (Live Answer); AM_AND_LIVE - run AMD, play separate live vs. machine sound; LIVE_WITH_AMD, run AMD, hang up if machine answers; LIVE_IMMEDIATE - no AMD, play live sound immediately
    """

    dialplan_xml: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dialplanXml"),
        pydantic.Field(
            alias="dialplanXml",
            description="IVR xml is a document which describes the dialplan to setup the IVR broadcast",
        ),
    ] = None
    """
    IVR xml is a document which describes the dialplan to setup the IVR broadcast
    """

    from_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fromNumber"),
        pydantic.Field(
            alias="fromNumber",
            description="Phone number in E.164 format (11-digit) or short code for text. Example: 12132000384, 67076",
        ),
    ] = None
    """
    Phone number in E.164 format (11-digit) or short code for text. Example: 12132000384, 67076
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    A unique id of broadcast (readonly)
    """

    labels: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Labels of a broadcast
    """

    last_modified: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastModified"),
        pydantic.Field(
            alias="lastModified",
            description="The time when a given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT ",
        ),
    ] = None
    """
    The time when a given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT 
    """

    local_time_restriction: typing_extensions.Annotated[
        typing.Optional[LocalTimeRestriction],
        FieldMetadata(alias="localTimeRestriction"),
        pydantic.Field(alias="localTimeRestriction"),
    ] = None
    max_active: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxActive"),
        pydantic.Field(
            alias="maxActive", description="Sets a maximum number of calls to be dialed by CallFire at once"
        ),
    ] = None
    """
    Sets a maximum number of calls to be dialed by CallFire at once
    """

    max_active_transfers: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxActiveTransfers"),
        pydantic.Field(alias="maxActiveTransfers", description="A maximum number of active transfers"),
    ] = None
    """
    A maximum number of active transfers
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A name of a broadcast
    """

    recipients: typing.Optional[typing.List[Recipient]] = pydantic.Field(default=None)
    """
    Recipients of a call broadcast, can be either existing contacts or a new ones
    """

    resume_next_day: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="resumeNextDay"),
        pydantic.Field(alias="resumeNextDay", description="If true resumes the unfinished campaign to the next day"),
    ] = None
    """
    If true resumes the unfinished campaign to the next day
    """

    retry_config: typing_extensions.Annotated[
        typing.Optional[RetryConfig], FieldMetadata(alias="retryConfig"), pydantic.Field(alias="retryConfig")
    ] = None
    schedules: typing.Optional[typing.List[Schedule]] = pydantic.Field(default=None)
    """
    A list of schedule objects which specifies a range of time when broadcast should be started and stopped. Supports the scheduling per day of week
    """

    sounds: typing.Optional[CallBroadcastSounds] = None
    status: typing.Optional[CallBroadcastStatus] = pydantic.Field(default=None)
    """
    A status of a broadcast (read only). SETUP - campaign isn't configured yet; START_PENDING - waiting for contact batch population; RUNNING - campaign is running; STOPPED - campaign is stopped; FINISHED - campaign is finished; ARCHIVED - campaign was archived
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
