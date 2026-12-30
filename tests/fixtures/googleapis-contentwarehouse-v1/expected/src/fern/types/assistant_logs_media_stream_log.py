

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_device_media_session_log import AssistantLogsDeviceMediaSessionLog


class AssistantLogsMediaStreamLog(UniversalBaseModel):
    """
    Media stream is composed of a media session and one or more devices which are hosting (playing) the session. Usually, a session is only hosted by one devcie. However, with cast group or stream transfer/expansion, a session could be hosted by multiple devices, which are playing the same session simultaneously.
    """

    device_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="deviceIndex"),
        pydantic.Field(
            alias="deviceIndex",
            description="The device index in this message is consistent with the device index in DeviceInfoLog. This field refers to the devices that hosting the session.",
        ),
    ] = None
    """
    The device index in this message is consistent with the device index in DeviceInfoLog. This field refers to the devices that hosting the session.
    """

    session: typing.Optional[AssistantLogsDeviceMediaSessionLog] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
