

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCoreTypesGovernedRingtoneTaskMetadataGenMlAlarmMetadata(UniversalBaseModel):
    """
    Metadata for machine learning generated audio samples. This will be similar to character alarms, Category will be set MEDIA but this metadata field will be used to identify the ringtone type on surface. (go/magenta-alarm-ringtones).
    """

    is_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isEnabled"), pydantic.Field(alias="isEnabled")
    ] = None
    ringtone_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ringtoneLabel"),
        pydantic.Field(alias="ringtoneLabel", description="Label for the generated ringtone."),
    ] = None
    """
    Label for the generated ringtone.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
