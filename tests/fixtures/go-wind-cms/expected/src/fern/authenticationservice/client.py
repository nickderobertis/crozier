

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.authentication_service_v1login_request_client_type import AuthenticationServiceV1LoginRequestClientType
from ..types.authentication_service_v1login_request_grant_type import AuthenticationServiceV1LoginRequestGrantType
from ..types.authentication_service_v1login_response import AuthenticationServiceV1LoginResponse
from .raw_client import AsyncRawAuthenticationserviceClient, RawAuthenticationserviceClient


OMIT = typing.cast(typing.Any, ...)


class AuthenticationserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthenticationserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthenticationserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthenticationserviceClient
        """
        return self._raw_client

    def login(
        self,
        *,
        grant_type: AuthenticationServiceV1LoginRequestGrantType,
        client_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        scope: typing.Optional[str] = OMIT,
        redirect_uri: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        username: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        mobile: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        refresh_token: typing.Optional[str] = OMIT,
        code: typing.Optional[str] = OMIT,
        client_type: typing.Optional[AuthenticationServiceV1LoginRequestClientType] = OMIT,
        device_id: typing.Optional[str] = OMIT,
        jti: typing.Optional[str] = OMIT,
        tenant_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuthenticationServiceV1LoginResponse:
        """
        登录

        Parameters
        ----------
        grant_type : AuthenticationServiceV1LoginRequestGrantType
            授权类型，此处的值固定为"password"，必选项。

        client_id : typing.Optional[str]
            客户端ID

        client_secret : typing.Optional[str]
            客户端密钥

        scope : typing.Optional[str]
            以空格分隔的用户授予范围列表。如果未提供，scope则授权任何范围，默认为空列表。

        redirect_uri : typing.Optional[str]
            跳转链接

        user_id : typing.Optional[int]
            用户ID

        username : typing.Optional[str]
            用户名

        email : typing.Optional[str]
            电子邮件地址

        mobile : typing.Optional[str]
            手机号

        password : typing.Optional[str]
            用户的密码

        refresh_token : typing.Optional[str]
            更新令牌，用来获取下一次的访问令牌，可选项。如果访问令牌将过期，则返回刷新令牌很有用，应用程序可以使用该刷新令牌来获取另一个访问令牌。但是，通过隐式授予颁发的令牌不能颁发刷新令牌。

        code : typing.Optional[str]
            授权请求中收到的一次性验证/认证码。(当使用授权码模式时)

        client_type : typing.Optional[AuthenticationServiceV1LoginRequestClientType]
            客户端类型

        device_id : typing.Optional[str]
            设备唯一标识（可选），用于设备绑定、推送、风控等

        jti : typing.Optional[str]
            建议客户端生成并提供 jti（JWT ID）作为唯一标识，服务端可据此防止重放攻击

        tenant_code : typing.Optional[str]
            租户编号，留空表示平台登录（平台超级管理员）；非空时按该编号解析对应租户

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthenticationServiceV1LoginResponse
            OK

        Examples
        --------
        from fern import AuthenticationServiceV1LoginRequestGrantType, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.authenticationservice.login(
            grant_type=AuthenticationServiceV1LoginRequestGrantType.PASSWORD,
        )
        """
        _response = self._raw_client.login(
            grant_type=grant_type,
            client_id=client_id,
            client_secret=client_secret,
            scope=scope,
            redirect_uri=redirect_uri,
            user_id=user_id,
            username=username,
            email=email,
            mobile=mobile,
            password=password,
            refresh_token=refresh_token,
            code=code,
            client_type=client_type,
            device_id=device_id,
            jti=jti,
            tenant_code=tenant_code,
            request_options=request_options,
        )
        return _response.data

    def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        登出

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.authenticationservice.logout()
        """
        _response = self._raw_client.logout(request_options=request_options)
        return _response.data

    def refreshtoken(
        self,
        *,
        grant_type: AuthenticationServiceV1LoginRequestGrantType,
        client_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        scope: typing.Optional[str] = OMIT,
        redirect_uri: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        username: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        mobile: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        refresh_token: typing.Optional[str] = OMIT,
        code: typing.Optional[str] = OMIT,
        client_type: typing.Optional[AuthenticationServiceV1LoginRequestClientType] = OMIT,
        device_id: typing.Optional[str] = OMIT,
        jti: typing.Optional[str] = OMIT,
        tenant_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuthenticationServiceV1LoginResponse:
        """
        刷新认证令牌

        Parameters
        ----------
        grant_type : AuthenticationServiceV1LoginRequestGrantType
            授权类型，此处的值固定为"password"，必选项。

        client_id : typing.Optional[str]
            客户端ID

        client_secret : typing.Optional[str]
            客户端密钥

        scope : typing.Optional[str]
            以空格分隔的用户授予范围列表。如果未提供，scope则授权任何范围，默认为空列表。

        redirect_uri : typing.Optional[str]
            跳转链接

        user_id : typing.Optional[int]
            用户ID

        username : typing.Optional[str]
            用户名

        email : typing.Optional[str]
            电子邮件地址

        mobile : typing.Optional[str]
            手机号

        password : typing.Optional[str]
            用户的密码

        refresh_token : typing.Optional[str]
            更新令牌，用来获取下一次的访问令牌，可选项。如果访问令牌将过期，则返回刷新令牌很有用，应用程序可以使用该刷新令牌来获取另一个访问令牌。但是，通过隐式授予颁发的令牌不能颁发刷新令牌。

        code : typing.Optional[str]
            授权请求中收到的一次性验证/认证码。(当使用授权码模式时)

        client_type : typing.Optional[AuthenticationServiceV1LoginRequestClientType]
            客户端类型

        device_id : typing.Optional[str]
            设备唯一标识（可选），用于设备绑定、推送、风控等

        jti : typing.Optional[str]
            建议客户端生成并提供 jti（JWT ID）作为唯一标识，服务端可据此防止重放攻击

        tenant_code : typing.Optional[str]
            租户编号，留空表示平台登录（平台超级管理员）；非空时按该编号解析对应租户

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthenticationServiceV1LoginResponse
            OK

        Examples
        --------
        from fern import AuthenticationServiceV1LoginRequestGrantType, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.authenticationservice.refreshtoken(
            grant_type=AuthenticationServiceV1LoginRequestGrantType.PASSWORD,
        )
        """
        _response = self._raw_client.refreshtoken(
            grant_type=grant_type,
            client_id=client_id,
            client_secret=client_secret,
            scope=scope,
            redirect_uri=redirect_uri,
            user_id=user_id,
            username=username,
            email=email,
            mobile=mobile,
            password=password,
            refresh_token=refresh_token,
            code=code,
            client_type=client_type,
            device_id=device_id,
            jti=jti,
            tenant_code=tenant_code,
            request_options=request_options,
        )
        return _response.data


class AsyncAuthenticationserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthenticationserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthenticationserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthenticationserviceClient
        """
        return self._raw_client

    async def login(
        self,
        *,
        grant_type: AuthenticationServiceV1LoginRequestGrantType,
        client_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        scope: typing.Optional[str] = OMIT,
        redirect_uri: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        username: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        mobile: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        refresh_token: typing.Optional[str] = OMIT,
        code: typing.Optional[str] = OMIT,
        client_type: typing.Optional[AuthenticationServiceV1LoginRequestClientType] = OMIT,
        device_id: typing.Optional[str] = OMIT,
        jti: typing.Optional[str] = OMIT,
        tenant_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuthenticationServiceV1LoginResponse:
        """
        登录

        Parameters
        ----------
        grant_type : AuthenticationServiceV1LoginRequestGrantType
            授权类型，此处的值固定为"password"，必选项。

        client_id : typing.Optional[str]
            客户端ID

        client_secret : typing.Optional[str]
            客户端密钥

        scope : typing.Optional[str]
            以空格分隔的用户授予范围列表。如果未提供，scope则授权任何范围，默认为空列表。

        redirect_uri : typing.Optional[str]
            跳转链接

        user_id : typing.Optional[int]
            用户ID

        username : typing.Optional[str]
            用户名

        email : typing.Optional[str]
            电子邮件地址

        mobile : typing.Optional[str]
            手机号

        password : typing.Optional[str]
            用户的密码

        refresh_token : typing.Optional[str]
            更新令牌，用来获取下一次的访问令牌，可选项。如果访问令牌将过期，则返回刷新令牌很有用，应用程序可以使用该刷新令牌来获取另一个访问令牌。但是，通过隐式授予颁发的令牌不能颁发刷新令牌。

        code : typing.Optional[str]
            授权请求中收到的一次性验证/认证码。(当使用授权码模式时)

        client_type : typing.Optional[AuthenticationServiceV1LoginRequestClientType]
            客户端类型

        device_id : typing.Optional[str]
            设备唯一标识（可选），用于设备绑定、推送、风控等

        jti : typing.Optional[str]
            建议客户端生成并提供 jti（JWT ID）作为唯一标识，服务端可据此防止重放攻击

        tenant_code : typing.Optional[str]
            租户编号，留空表示平台登录（平台超级管理员）；非空时按该编号解析对应租户

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthenticationServiceV1LoginResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AuthenticationServiceV1LoginRequestGrantType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authenticationservice.login(
                grant_type=AuthenticationServiceV1LoginRequestGrantType.PASSWORD,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.login(
            grant_type=grant_type,
            client_id=client_id,
            client_secret=client_secret,
            scope=scope,
            redirect_uri=redirect_uri,
            user_id=user_id,
            username=username,
            email=email,
            mobile=mobile,
            password=password,
            refresh_token=refresh_token,
            code=code,
            client_type=client_type,
            device_id=device_id,
            jti=jti,
            tenant_code=tenant_code,
            request_options=request_options,
        )
        return _response.data

    async def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        登出

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authenticationservice.logout()


        asyncio.run(main())
        """
        _response = await self._raw_client.logout(request_options=request_options)
        return _response.data

    async def refreshtoken(
        self,
        *,
        grant_type: AuthenticationServiceV1LoginRequestGrantType,
        client_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        scope: typing.Optional[str] = OMIT,
        redirect_uri: typing.Optional[str] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        username: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        mobile: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        refresh_token: typing.Optional[str] = OMIT,
        code: typing.Optional[str] = OMIT,
        client_type: typing.Optional[AuthenticationServiceV1LoginRequestClientType] = OMIT,
        device_id: typing.Optional[str] = OMIT,
        jti: typing.Optional[str] = OMIT,
        tenant_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuthenticationServiceV1LoginResponse:
        """
        刷新认证令牌

        Parameters
        ----------
        grant_type : AuthenticationServiceV1LoginRequestGrantType
            授权类型，此处的值固定为"password"，必选项。

        client_id : typing.Optional[str]
            客户端ID

        client_secret : typing.Optional[str]
            客户端密钥

        scope : typing.Optional[str]
            以空格分隔的用户授予范围列表。如果未提供，scope则授权任何范围，默认为空列表。

        redirect_uri : typing.Optional[str]
            跳转链接

        user_id : typing.Optional[int]
            用户ID

        username : typing.Optional[str]
            用户名

        email : typing.Optional[str]
            电子邮件地址

        mobile : typing.Optional[str]
            手机号

        password : typing.Optional[str]
            用户的密码

        refresh_token : typing.Optional[str]
            更新令牌，用来获取下一次的访问令牌，可选项。如果访问令牌将过期，则返回刷新令牌很有用，应用程序可以使用该刷新令牌来获取另一个访问令牌。但是，通过隐式授予颁发的令牌不能颁发刷新令牌。

        code : typing.Optional[str]
            授权请求中收到的一次性验证/认证码。(当使用授权码模式时)

        client_type : typing.Optional[AuthenticationServiceV1LoginRequestClientType]
            客户端类型

        device_id : typing.Optional[str]
            设备唯一标识（可选），用于设备绑定、推送、风控等

        jti : typing.Optional[str]
            建议客户端生成并提供 jti（JWT ID）作为唯一标识，服务端可据此防止重放攻击

        tenant_code : typing.Optional[str]
            租户编号，留空表示平台登录（平台超级管理员）；非空时按该编号解析对应租户

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthenticationServiceV1LoginResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AuthenticationServiceV1LoginRequestGrantType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.authenticationservice.refreshtoken(
                grant_type=AuthenticationServiceV1LoginRequestGrantType.PASSWORD,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.refreshtoken(
            grant_type=grant_type,
            client_id=client_id,
            client_secret=client_secret,
            scope=scope,
            redirect_uri=redirect_uri,
            user_id=user_id,
            username=username,
            email=email,
            mobile=mobile,
            password=password,
            refresh_token=refresh_token,
            code=code,
            client_type=client_type,
            device_id=device_id,
            jti=jti,
            tenant_code=tenant_code,
            request_options=request_options,
        )
        return _response.data
