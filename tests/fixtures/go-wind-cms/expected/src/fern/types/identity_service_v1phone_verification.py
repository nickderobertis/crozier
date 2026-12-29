

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IdentityServiceV1PhoneVerification(UniversalBaseModel):
    """
    手机验证
    """

    phone: typing.Optional[str] = pydantic.Field(default=None)
    """
    手机号码，带国家码
    """

    code: str = pydantic.Field()
    """
    短信验证码
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
