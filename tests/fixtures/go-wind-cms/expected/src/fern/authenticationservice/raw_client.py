

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.authentication_service_v1login_request_client_type import AuthenticationServiceV1LoginRequestClientType
from ..types.authentication_service_v1login_request_grant_type import AuthenticationServiceV1LoginRequestGrantType
from ..types.authentication_service_v1login_response import AuthenticationServiceV1LoginResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAuthenticationserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[AuthenticationServiceV1LoginResponse]:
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
        HttpResponse[AuthenticationServiceV1LoginResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/login",
            method="POST",
            json={
                "grant_type": grant_type,
                "client_id": client_id,
                "client_secret": client_secret,
                "scope": scope,
                "redirect_uri": redirect_uri,
                "user_id": user_id,
                "username": username,
                "email": email,
                "mobile": mobile,
                "password": password,
                "refresh_token": refresh_token,
                "code": code,
                "client_type": client_type,
                "device_id": device_id,
                "jti": jti,
                "tenant_code": tenant_code,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuthenticationServiceV1LoginResponse,
                    parse_obj_as(
                        type_=AuthenticationServiceV1LoginResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        登出

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/logout",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[AuthenticationServiceV1LoginResponse]:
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
        HttpResponse[AuthenticationServiceV1LoginResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/refresh-token",
            method="POST",
            json={
                "grant_type": grant_type,
                "client_id": client_id,
                "client_secret": client_secret,
                "scope": scope,
                "redirect_uri": redirect_uri,
                "user_id": user_id,
                "username": username,
                "email": email,
                "mobile": mobile,
                "password": password,
                "refresh_token": refresh_token,
                "code": code,
                "client_type": client_type,
                "device_id": device_id,
                "jti": jti,
                "tenant_code": tenant_code,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuthenticationServiceV1LoginResponse,
                    parse_obj_as(
                        type_=AuthenticationServiceV1LoginResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawAuthenticationserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[AuthenticationServiceV1LoginResponse]:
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
        AsyncHttpResponse[AuthenticationServiceV1LoginResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/login",
            method="POST",
            json={
                "grant_type": grant_type,
                "client_id": client_id,
                "client_secret": client_secret,
                "scope": scope,
                "redirect_uri": redirect_uri,
                "user_id": user_id,
                "username": username,
                "email": email,
                "mobile": mobile,
                "password": password,
                "refresh_token": refresh_token,
                "code": code,
                "client_type": client_type,
                "device_id": device_id,
                "jti": jti,
                "tenant_code": tenant_code,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuthenticationServiceV1LoginResponse,
                    parse_obj_as(
                        type_=AuthenticationServiceV1LoginResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> AsyncHttpResponse[None]:
        """
        登出

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/logout",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[AuthenticationServiceV1LoginResponse]:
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
        AsyncHttpResponse[AuthenticationServiceV1LoginResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/refresh-token",
            method="POST",
            json={
                "grant_type": grant_type,
                "client_id": client_id,
                "client_secret": client_secret,
                "scope": scope,
                "redirect_uri": redirect_uri,
                "user_id": user_id,
                "username": username,
                "email": email,
                "mobile": mobile,
                "password": password,
                "refresh_token": refresh_token,
                "code": code,
                "client_type": client_type,
                "device_id": device_id,
                "jti": jti,
                "tenant_code": tenant_code,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AuthenticationServiceV1LoginResponse,
                    parse_obj_as(
                        type_=AuthenticationServiceV1LoginResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
