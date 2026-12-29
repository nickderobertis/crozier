

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_downtime_schedule import AssistantApiSettingsDowntimeSchedule


class AssistantApiSettingsLabeledDowntimeSchedule(UniversalBaseModel):
    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="User-provided name for this schedule."),
    ] = None
    """
    User-provided name for this schedule.
    """

    schedule: typing.Optional[AssistantApiSettingsDowntimeSchedule] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
