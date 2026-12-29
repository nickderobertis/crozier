

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .local_time_restriction import LocalTimeRestriction
from .media import Media
from .schedule import Schedule
from .text_broadcast_big_message_strategy import TextBroadcastBigMessageStrategy
from .text_broadcast_status import TextBroadcastStatus
from .text_recipient import TextRecipient


class TextBroadcast(UniversalBaseModel):
    """
    A text campaign allows you to send a text message to a number of recipients. It supports scheduling, retry logic and pattern-based messages
    """

    big_message_strategy: typing_extensions.Annotated[
        typing.Optional[TextBroadcastBigMessageStrategy],
        FieldMetadata(alias="bigMessageStrategy"),
        pydantic.Field(
            alias="bigMessageStrategy",
            description="If message length exceeds 160 characters, multiple messages will be sent, SEND_MULTIPLE strategy is chosen by default. Available values: SEND_MULTIPLE - send text as multiple messages, DO_NOT_SEND - do not send text if it exceeds 160 characters, TRIM - trims text message to 160 characters",
        ),
    ] = None
    """
    If message length exceeds 160 characters, multiple messages will be sent, SEND_MULTIPLE strategy is chosen by default. Available values: SEND_MULTIPLE - send text as multiple messages, DO_NOT_SEND - do not send text if it exceeds 160 characters, TRIM - trims text message to 160 characters
    """

    from_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fromNumber"),
        pydantic.Field(
            alias="fromNumber",
            description="A phone number in E.164 format (11-digit) or short code. Example: 12132000384, 67076, etc",
        ),
    ] = None
    """
    A phone number in E.164 format (11-digit) or short code. Example: 12132000384, 67076, etc
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    A unique id of a broadcast
    """

    labels: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A labels of a broadcast
    """

    last_modified: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastModified"),
        pydantic.Field(
            alias="lastModified",
            description="A time when the given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000",
        ),
    ] = None
    """
    A time when the given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000
    """

    local_time_restriction: typing_extensions.Annotated[
        typing.Optional[LocalTimeRestriction],
        FieldMetadata(alias="localTimeRestriction"),
        pydantic.Field(alias="localTimeRestriction"),
    ] = None
    max_active: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxActive"),
        pydantic.Field(alias="maxActive", description="A maximum number of texts that CallFire dials at once"),
    ] = None
    """
    A maximum number of texts that CallFire dials at once
    """

    media: typing.Optional[typing.List[Media]] = pydantic.Field(default=None)
    """
    ~
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    A text message
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A name of a broadcast
    """

    recipients: typing.Optional[typing.List[TextRecipient]] = pydantic.Field(default=None)
    """
    Recipients of a text campaign, can be an existing contacts or a new one
    """

    resume_next_day: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="resumeNextDay"),
        pydantic.Field(alias="resumeNextDay", description="~"),
    ] = None
    """
    ~
    """

    schedules: typing.Optional[typing.List[Schedule]] = pydantic.Field(default=None)
    """
    ~
    """

    status: typing.Optional[TextBroadcastStatus] = pydantic.Field(default=None)
    """
    A status of a broadcast. SETUP - campaign isn't configured yet; START_PENDING - waiting for contact batch population; RUNNING - campaign is running; STOPPED - campaign is stopped; FINISHED - campaign is finished; ARCHIVED - campaign was archived
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
