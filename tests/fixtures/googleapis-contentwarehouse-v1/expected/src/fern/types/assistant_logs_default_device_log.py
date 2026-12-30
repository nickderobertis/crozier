

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_device_info_log import AssistantLogsDeviceInfoLog


class AssistantLogsDefaultDeviceLog(UniversalBaseModel):
    """
    Log device info of default speaker and tv
    """

    default_speaker: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceInfoLog],
        FieldMetadata(alias="defaultSpeaker"),
        pydantic.Field(alias="defaultSpeaker"),
    ] = None
    default_tv: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceInfoLog], FieldMetadata(alias="defaultTv"), pydantic.Field(alias="defaultTv")
    ] = None
    source_device_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceDeviceId"), pydantic.Field(alias="sourceDeviceId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
