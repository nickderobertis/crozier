

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .device_details_lens import DeviceDetailsLens


class DeviceDetails(UniversalBaseModel):
    label: typing.Optional[str] = None
    display: typing.Optional[bool] = None
    product: typing.Optional[str] = None
    serial: typing.Optional[str] = None
    version: typing.Optional[str] = None
    lens: typing.Optional[DeviceDetailsLens] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
