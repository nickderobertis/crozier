

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .audio_device import AudioDevice
from .backend_info import BackendInfo


class BackendDeviceGroup(BackendInfo):
    devices: typing.List[AudioDevice]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
