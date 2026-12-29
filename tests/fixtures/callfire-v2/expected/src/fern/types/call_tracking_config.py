

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_analytics import GoogleAnalytics
from .weekly_schedule import WeeklySchedule


class CallTrackingConfig(UniversalBaseModel):
    """
    Call tracking configuration allows you track incoming calls, analyze, respond to customers using sms or voice replies. For more information see [call tracking page](https://www.callfire.com/products/call-tracking)
    """

    failed_transfer_sound_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="failedTransferSoundId"),
        pydantic.Field(
            alias="failedTransferSoundId",
            description="An id of sound file, played if caller can not be connected to transfer number for any reason",
        ),
    ] = None
    """
    An id of sound file, played if caller can not be connected to transfer number for any reason
    """

    google_analytics: typing_extensions.Annotated[
        typing.Optional[GoogleAnalytics],
        FieldMetadata(alias="googleAnalytics"),
        pydantic.Field(alias="googleAnalytics"),
    ] = None
    intro_sound_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="introSoundId"),
        pydantic.Field(alias="introSoundId", description="An id of sound file, played if call is answered"),
    ] = None
    """
    An id of sound file, played if call is answered
    """

    recorded: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Records all inbound calls
    """

    screen: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Screens the incoming calls
    """

    transfer_numbers: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="transferNumbers"),
        pydantic.Field(
            alias="transferNumbers",
            description="List of phone numbers in E.164 format (11-digit) are used for transfer. Example: 12132000384",
        ),
    ] = None
    """
    List of phone numbers in E.164 format (11-digit) are used for transfer. Example: 12132000384
    """

    voicemail: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enables voicemail if call is not transferred
    """

    voicemail_sound_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="voicemailSoundId"),
        pydantic.Field(
            alias="voicemailSoundId",
            description="An id of sound file, played if voicemail is enabled and a call isn't transferred",
        ),
    ] = None
    """
    An id of sound file, played if voicemail is enabled and a call isn't transferred
    """

    weekly_schedule: typing_extensions.Annotated[
        typing.Optional[WeeklySchedule], FieldMetadata(alias="weeklySchedule"), pydantic.Field(alias="weeklySchedule")
    ] = None
    whisper_sound_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="whisperSoundId"),
        pydantic.Field(alias="whisperSoundId", description="An id of sound file, played if call is screened"),
    ] = None
    """
    An id of sound file, played if call is screened
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
