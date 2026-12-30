

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.authorized_audio_device import AuthorizedAudioDevice
from ...types.backend_device_group import BackendDeviceGroup


class ListAudioDevicesResponse(UniversalBaseModel):
    backends: typing.List[BackendDeviceGroup]
    authorized: typing.List[AuthorizedAudioDevice]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
