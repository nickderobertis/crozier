

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_governed_ringtone_task_metadata_on_device_alarm_metadata_on_device_alarm_sound import (
    AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound,
)


class AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadata(UniversalBaseModel):
    """
    This describes the alarm sound resource enum and the alarm sound label for the on device alarm sound. On-device ringtones are product specific, hence Opal/UI layer will be responsible for populating this metadata at creation/edit. The enum map will be used to convert to an internal resource id used by libassistant for accessing the asset which are not exposed to UI.
    """

    on_device_alarm_sound: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound],
        FieldMetadata(alias="onDeviceAlarmSound"),
        pydantic.Field(
            alias="onDeviceAlarmSound", description="Opal/UI layer will set this bit based on the user selection."
        ),
    ] = None
    """
    Opal/UI layer will set this bit based on the user selection.
    """

    on_device_alarm_sound_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="onDeviceAlarmSoundLabel"),
        pydantic.Field(
            alias="onDeviceAlarmSoundLabel",
            description="A string label to identify the alarm sound name. Opal/UI layer will set this as per product definition. This will be used to display the name of the selected ringtone.",
        ),
    ] = None
    """
    A string label to identify the alarm sound name. Opal/UI layer will set this as per product definition. This will be used to display the name of the selected ringtone.
    """

    tts_service_request_bytes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ttsServiceRequestBytes"),
        pydantic.Field(
            alias="ttsServiceRequestBytes",
            description="This is used to call S3 to realize the TTS. Is in the form of bytes because of a circular dependency issue in libassistant protos. It is a serialized proto of type speech.s3.TtsServiceRequest. This request will contain an ssml with the url to the ringtone files hosted on gstatic.",
        ),
    ] = None
    """
    This is used to call S3 to realize the TTS. Is in the form of bytes because of a circular dependency issue in libassistant protos. It is a serialized proto of type speech.s3.TtsServiceRequest. This request will contain an ssml with the url to the ringtone files hosted on gstatic.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
