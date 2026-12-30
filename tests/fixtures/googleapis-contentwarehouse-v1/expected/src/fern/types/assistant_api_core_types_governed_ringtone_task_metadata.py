

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_governed_ringtone_task_metadata_category import (
    AssistantApiCoreTypesGovernedRingtoneTaskMetadataCategory,
)
from .assistant_api_core_types_governed_ringtone_task_metadata_character_alarm_metadata import (
    AssistantApiCoreTypesGovernedRingtoneTaskMetadataCharacterAlarmMetadata,
)
from .assistant_api_core_types_governed_ringtone_task_metadata_funtime_metadata import (
    AssistantApiCoreTypesGovernedRingtoneTaskMetadataFuntimeMetadata,
)
from .assistant_api_core_types_governed_ringtone_task_metadata_gen_ml_alarm_metadata import (
    AssistantApiCoreTypesGovernedRingtoneTaskMetadataGenMlAlarmMetadata,
)
from .assistant_api_core_types_governed_ringtone_task_metadata_gentle_wake_info import (
    AssistantApiCoreTypesGovernedRingtoneTaskMetadataGentleWakeInfo,
)
from .assistant_api_core_types_governed_ringtone_task_metadata_on_device_alarm_metadata import (
    AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadata,
)
from .assistant_api_core_types_governed_ringtone_task_metadata_on_device_alarm_sound import (
    AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound,
)
from .assistant_api_core_types_governed_ringtone_task_metadata_routine_alarm_metadata import (
    AssistantApiCoreTypesGovernedRingtoneTaskMetadataRoutineAlarmMetadata,
)


class AssistantApiCoreTypesGovernedRingtoneTaskMetadata(UniversalBaseModel):
    """
    LINT.IfChange Task metadata information describing the ringtone. IMPORTANT: The definition of RingtoneTaskMetadata proto is being moved to //assistant/api/core_types/ringtone_task_metadata.proto. All existing references will be updated to point to the new location. If you are adding a reference, use the new one instead. Next id: 11
    """

    category: typing.Optional[AssistantApiCoreTypesGovernedRingtoneTaskMetadataCategory] = pydantic.Field(default=None)
    """
    The category related with the ringtone. It's used to generate ringtone related with the category if the entity_mid is not be populated. E.g. for instrument, the ringtone may be piano sound.
    """

    character_alarm_metadata: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesGovernedRingtoneTaskMetadataCharacterAlarmMetadata],
        FieldMetadata(alias="characterAlarmMetadata"),
        pydantic.Field(alias="characterAlarmMetadata"),
    ] = None
    character_tag: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="characterTag"), pydantic.Field(alias="characterTag")
    ] = None
    entity_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="entityMid"),
        pydantic.Field(
            alias="entityMid",
            description='The freebase mid of the entity related to the ringtone. It will be used to generate the ringtone for the alarm or timer (with support for i18n). For instance, for the "cat" mid, the related ringtone will be a cat sound in some language, and for the "Beyonce" mid, the ringtone will be, e.g., a playlist of Beyonce\'s best hits.',
        ),
    ] = None
    """
    The freebase mid of the entity related to the ringtone. It will be used to generate the ringtone for the alarm or timer (with support for i18n). For instance, for the "cat" mid, the related ringtone will be a cat sound in some language, and for the "Beyonce" mid, the ringtone will be, e.g., a playlist of Beyonce's best hits.
    """

    funtime_metadata: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesGovernedRingtoneTaskMetadataFuntimeMetadata],
        FieldMetadata(alias="funtimeMetadata"),
        pydantic.Field(alias="funtimeMetadata"),
    ] = None
    gen_ml_alarm_metadata: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesGovernedRingtoneTaskMetadataGenMlAlarmMetadata],
        FieldMetadata(alias="genMlAlarmMetadata"),
        pydantic.Field(alias="genMlAlarmMetadata"),
    ] = None
    gentle_wake_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesGovernedRingtoneTaskMetadataGentleWakeInfo],
        FieldMetadata(alias="gentleWakeInfo"),
        pydantic.Field(alias="gentleWakeInfo", description="Gentle wake information for this alarm."),
    ] = None
    """
    Gentle wake information for this alarm.
    """

    on_device_alarm_metadata: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadata],
        FieldMetadata(alias="onDeviceAlarmMetadata"),
        pydantic.Field(alias="onDeviceAlarmMetadata"),
    ] = None
    on_device_alarm_sound: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound],
        FieldMetadata(alias="onDeviceAlarmSound"),
        pydantic.Field(alias="onDeviceAlarmSound", description="Will be deprecated. Use OnDeviceAlarmMetadata."),
    ] = None
    """
    Will be deprecated. Use OnDeviceAlarmMetadata.
    """

    routine_alarm_metadata: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesGovernedRingtoneTaskMetadataRoutineAlarmMetadata],
        FieldMetadata(alias="routineAlarmMetadata"),
        pydantic.Field(alias="routineAlarmMetadata"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
