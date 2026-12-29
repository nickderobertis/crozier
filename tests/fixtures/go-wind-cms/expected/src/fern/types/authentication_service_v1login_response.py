

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .authentication_service_v1login_response_token_type import AuthenticationServiceV1LoginResponseTokenType


class AuthenticationServiceV1LoginResponse(UniversalBaseModel):
    """
    用户登录 - 回应
    """

    token_type: typing.Optional[AuthenticationServiceV1LoginResponseTokenType] = pydantic.Field(default=None)
    """
    令牌的类型，该值大小写不敏感，必选项，可以是bearer类型或mac类型，通常只是字符串“Bearer”。
    """

    access_token: typing.Optional[str] = pydantic.Field(default=None)
    """
    访问令牌，必选项。授权服务器颁发的访问令牌字符串。
    """

    expires_in: typing.Optional[str] = pydantic.Field(default=None)
    """
    访问令牌过期时间（秒）
    """

    refresh_token: typing.Optional[str] = pydantic.Field(default=None)
    """
    更新令牌，用来获取下一次的访问令牌，可选项。如果访问令牌将过期，则返回刷新令牌很有用，应用程序可以使用该刷新令牌来获取另一个访问令牌。但是，通过隐式授予颁发的令牌不能颁发刷新令牌。
    """

    scope: typing.Optional[str] = pydantic.Field(default=None)
    """
    以空格分隔的用户授予范围列表。如果未提供，scope则授权任何范围，默认为空列表。
    """

    refresh_expires_in: typing.Optional[str] = pydantic.Field(default=None)
    """
    刷新令牌过期时间（秒）
    """

    id_token: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID 令牌，OpenID Connect 扩展中定义的 JWT 格式令牌
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
