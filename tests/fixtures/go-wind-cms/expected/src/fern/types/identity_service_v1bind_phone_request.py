

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IdentityServiceV1BindPhoneRequest(UniversalBaseModel):
    phone: typing.Optional[str] = pydantic.Field(default=None)
    """
    手机号码
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    验证码
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
