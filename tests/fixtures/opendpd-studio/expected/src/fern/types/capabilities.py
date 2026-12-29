

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .device_info import DeviceInfo


class Capabilities(UniversalBaseModel):
    custom_dataset_imports: typing.Optional[bool] = None
    devices: typing.List[DeviceInfo]
    note: str
    version: str
    workspace: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
