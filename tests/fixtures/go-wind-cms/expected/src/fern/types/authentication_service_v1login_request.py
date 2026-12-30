

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .authentication_service_v1login_request_client_type import AuthenticationServiceV1LoginRequestClientType
from .authentication_service_v1login_request_grant_type import AuthenticationServiceV1LoginRequestGrantType


class AuthenticationServiceV1LoginRequest(UniversalBaseModel):
    """
    用户登录 - 请求
    """

    grant_type: AuthenticationServiceV1LoginRequestGrantType = pydantic.Field()
    """
    授权类型，此处的值固定为"password"，必选项。
    """

    client_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    客户端ID
    """

    client_secret: typing.Optional[str] = pydantic.Field(default=None)
    """
    客户端密钥
    """

    scope: typing.Optional[str] = pydantic.Field(default=None)
    """
    以空格分隔的用户授予范围列表。如果未提供，scope则授权任何范围，默认为空列表。
    """

    redirect_uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    跳转链接
    """

    user_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    用户ID
    """

    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    用户名
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    电子邮件地址
    """

    mobile: typing.Optional[str] = pydantic.Field(default=None)
    """
    手机号
    """

    password: typing.Optional[str] = pydantic.Field(default=None)
    """
    用户的密码
    """

    refresh_token: typing.Optional[str] = pydantic.Field(default=None)
    """
    更新令牌，用来获取下一次的访问令牌，可选项。如果访问令牌将过期，则返回刷新令牌很有用，应用程序可以使用该刷新令牌来获取另一个访问令牌。但是，通过隐式授予颁发的令牌不能颁发刷新令牌。
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    授权请求中收到的一次性验证/认证码。(当使用授权码模式时)
    """

    client_type: typing.Optional[AuthenticationServiceV1LoginRequestClientType] = pydantic.Field(default=None)
    """
    客户端类型
    """

    device_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    设备唯一标识（可选），用于设备绑定、推送、风控等
    """

    jti: typing.Optional[str] = pydantic.Field(default=None)
    """
    建议客户端生成并提供 jti（JWT ID）作为唯一标识，服务端可据此防止重放攻击
    """

    tenant_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    租户编号，留空表示平台登录（平台超级管理员）；非空时按该编号解析对应租户
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
