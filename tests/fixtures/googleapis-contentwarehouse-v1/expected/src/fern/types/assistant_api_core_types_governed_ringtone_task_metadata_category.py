

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesGovernedRingtoneTaskMetadataCategory(enum.StrEnum):
    """
    The category related with the ringtone. It's used to generate ringtone related with the category if the entity_mid is not be populated. E.g. for instrument, the ringtone may be piano sound.
    """

    UNKNOWN_CATEGORY = "UNKNOWN_CATEGORY"
    ANIMAL = "ANIMAL"
    CHARACTER = "CHARACTER"
    EMOTION = "EMOTION"
    INSTRUMENT = "INSTRUMENT"
    MEDIA = "MEDIA"
    SPORTS_EQUIPMENT = "SPORTS_EQUIPMENT"
    VEHICLE = "VEHICLE"
    ON_DEVICE = "ON_DEVICE"
    FUNTIME = "FUNTIME"

    def visit(
        self,
        unknown_category: typing.Callable[[], T_Result],
        animal: typing.Callable[[], T_Result],
        character: typing.Callable[[], T_Result],
        emotion: typing.Callable[[], T_Result],
        instrument: typing.Callable[[], T_Result],
        media: typing.Callable[[], T_Result],
        sports_equipment: typing.Callable[[], T_Result],
        vehicle: typing.Callable[[], T_Result],
        on_device: typing.Callable[[], T_Result],
        funtime: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataCategory.UNKNOWN_CATEGORY:
            return unknown_category()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataCategory.ANIMAL:
            return animal()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataCategory.CHARACTER:
            return character()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataCategory.EMOTION:
            return emotion()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataCategory.INSTRUMENT:
            return instrument()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataCategory.MEDIA:
            return media()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataCategory.SPORTS_EQUIPMENT:
            return sports_equipment()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataCategory.VEHICLE:
            return vehicle()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataCategory.ON_DEVICE:
            return on_device()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataCategory.FUNTIME:
            return funtime()
