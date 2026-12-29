

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .otp_status import OtpStatus
from .otp_strategy import OtpStrategy


class Otp(UniversalBaseModel):
    status: OtpStatus
    strategy: OtpStrategy
    attempts: int
    expire_at: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
