

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .device_store_info import DeviceStoreInfo
from .env_store_info import EnvStoreInfo
from .port_store_info import PortStoreInfo
from .volume_store_info import VolumeStoreInfo


class AppStoreInfo(UniversalBaseModel):
    """
    > Do not mistake it as *information of AppStore* which does not exist.
    """

    image: str
    envs: typing.List[EnvStoreInfo]
    ports: typing.List[PortStoreInfo]
    volumes: typing.List[VolumeStoreInfo]
    devices: typing.List[DeviceStoreInfo]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
