

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IdentityServiceV1EmailVerification(UniversalBaseModel):
    """
    邮箱验证
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    邮箱地址
    """

    code: str = pydantic.Field()
    """
    邮箱验证码
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
