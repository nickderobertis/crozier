

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .totp_device_create import TotpDeviceCreate


class ResponseAsyncTotpDeviceCreate(UniversalBaseModel):
    state: typing.Optional[str] = None
    data: TotpDeviceCreate

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
