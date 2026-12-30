

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCoreTypesGovernedRingtoneTaskMetadataGentleWakeInfo(UniversalBaseModel):
    """
    Gentle wake actions like slowly brightening the room/device screen leading up to the alarm firing (go/cube-gentle-wake-up).
    """

    effect_duration_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="effectDurationMs"),
        pydantic.Field(
            alias="effectDurationMs",
            description="Specifies how long the effect lasts. Allowed for effect to last after the alarm has started ringing. If unset or negative or 0, effect is assumed to last until alarm trigger time.",
        ),
    ] = None
    """
    Specifies how long the effect lasts. Allowed for effect to last after the alarm has started ringing. If unset or negative or 0, effect is assumed to last until alarm trigger time.
    """

    is_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isEnabled"),
        pydantic.Field(
            alias="isEnabled",
            description="Indicates if gentle wake action is to be performed before this alarm fires. This is enabled only if the device supports sunrise alarm capability. http://cs/symbol:assistant.api.SunriseFeaturesSupport",
        ),
    ] = None
    """
    Indicates if gentle wake action is to be performed before this alarm fires. This is enabled only if the device supports sunrise alarm capability. http://cs/symbol:assistant.api.SunriseFeaturesSupport
    """

    start_timedelta_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTimedeltaMs"),
        pydantic.Field(
            alias="startTimedeltaMs",
            description="Specifies how long before the alarm fire time, the wakeup effect will start. ALWAYS POSITIVE.",
        ),
    ] = None
    """
    Specifies how long before the alarm fire time, the wakeup effect will start. ALWAYS POSITIVE.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
