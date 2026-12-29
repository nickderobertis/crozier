

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_media_stream_log import AssistantLogsMediaStreamLog


class AssistantLogsAllMediaStreamLog(UniversalBaseModel):
    streams: typing.Optional[typing.List[AssistantLogsMediaStreamLog]] = pydantic.Field(default=None)
    """
    All active media streams while the user issues the query.
    """

    target_stream: typing_extensions.Annotated[
        typing.Optional[AssistantLogsMediaStreamLog],
        FieldMetadata(alias="targetStream"),
        pydantic.Field(
            alias="targetStream",
            description="The stream selected by stream transfer logic to be transferred to another device. It will be empty for other features. Target_stream is different from target_device since target_stream could have multiple devices.",
        ),
    ] = None
    """
    The stream selected by stream transfer logic to be transferred to another device. It will be empty for other features. Target_stream is different from target_device since target_stream could have multiple devices.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
