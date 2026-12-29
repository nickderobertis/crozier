

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.identity_service_v1bind_email_request import IdentityServiceV1BindEmailRequest
from ..types.identity_service_v1bind_phone_request import IdentityServiceV1BindPhoneRequest
from ..types.identity_service_v1email_verification import IdentityServiceV1EmailVerification
from ..types.identity_service_v1phone_verification import IdentityServiceV1PhoneVerification
from ..types.identity_service_v1user import IdentityServiceV1User
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawUserprofileserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def getuser(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[IdentityServiceV1User]:
        """
        获取用户资料

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IdentityServiceV1User]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/me",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IdentityServiceV1User,
                    parse_obj_as(
                        type_=IdentityServiceV1User,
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

    def updateuser(
        self,
        *,
        data: IdentityServiceV1User,
        id: typing.Optional[int] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        allow_missing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        更新用户资料

        Parameters
        ----------
        data : IdentityServiceV1User

        id : typing.Optional[int]

        update_mask : typing.Optional[str]
            要更新的字段列表

        allow_missing : typing.Optional[bool]
            如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/me",
            method="PUT",
            json={
                "id": id,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=IdentityServiceV1User, direction="write"
                ),
                "updateMask": update_mask,
                "allowMissing": allow_missing,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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

    def bindcontact(
        self,
        *,
        phone: typing.Optional[IdentityServiceV1BindPhoneRequest] = OMIT,
        email: typing.Optional[IdentityServiceV1BindEmailRequest] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        绑定手机号码/邮箱

        Parameters
        ----------
        phone : typing.Optional[IdentityServiceV1BindPhoneRequest]

        email : typing.Optional[IdentityServiceV1BindEmailRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/me/contact",
            method="POST",
            json={
                "phone": convert_and_respect_annotation_metadata(
                    object_=phone, annotation=IdentityServiceV1BindPhoneRequest, direction="write"
                ),
                "email": convert_and_respect_annotation_metadata(
                    object_=email, annotation=IdentityServiceV1BindEmailRequest, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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

    def verifycontact(
        self,
        *,
        phone: typing.Optional[IdentityServiceV1PhoneVerification] = OMIT,
        email: typing.Optional[IdentityServiceV1EmailVerification] = OMIT,
        verification_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        验证手机号码/邮箱

        Parameters
        ----------
        phone : typing.Optional[IdentityServiceV1PhoneVerification]

        email : typing.Optional[IdentityServiceV1EmailVerification]

        verification_id : typing.Optional[str]
            服务端生成的验证码会话ID（可选）

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/me/contact/verify",
            method="POST",
            json={
                "phone": convert_and_respect_annotation_metadata(
                    object_=phone, annotation=IdentityServiceV1PhoneVerification, direction="write"
                ),
                "email": convert_and_respect_annotation_metadata(
                    object_=email, annotation=IdentityServiceV1EmailVerification, direction="write"
                ),
                "verificationId": verification_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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

    def changepassword(
        self,
        *,
        old_password: typing.Optional[str] = OMIT,
        new_password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        修改用户密码

        Parameters
        ----------
        old_password : typing.Optional[str]
            旧密码

        new_password : typing.Optional[str]
            新密码

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/me/password",
            method="POST",
            json={
                "oldPassword": old_password,
                "newPassword": new_password,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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


class AsyncRawUserprofileserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def getuser(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[IdentityServiceV1User]:
        """
        获取用户资料

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IdentityServiceV1User]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/me",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IdentityServiceV1User,
                    parse_obj_as(
                        type_=IdentityServiceV1User,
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

    async def updateuser(
        self,
        *,
        data: IdentityServiceV1User,
        id: typing.Optional[int] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        allow_missing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        更新用户资料

        Parameters
        ----------
        data : IdentityServiceV1User

        id : typing.Optional[int]

        update_mask : typing.Optional[str]
            要更新的字段列表

        allow_missing : typing.Optional[bool]
            如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/me",
            method="PUT",
            json={
                "id": id,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=IdentityServiceV1User, direction="write"
                ),
                "updateMask": update_mask,
                "allowMissing": allow_missing,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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

    async def bindcontact(
        self,
        *,
        phone: typing.Optional[IdentityServiceV1BindPhoneRequest] = OMIT,
        email: typing.Optional[IdentityServiceV1BindEmailRequest] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        绑定手机号码/邮箱

        Parameters
        ----------
        phone : typing.Optional[IdentityServiceV1BindPhoneRequest]

        email : typing.Optional[IdentityServiceV1BindEmailRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/me/contact",
            method="POST",
            json={
                "phone": convert_and_respect_annotation_metadata(
                    object_=phone, annotation=IdentityServiceV1BindPhoneRequest, direction="write"
                ),
                "email": convert_and_respect_annotation_metadata(
                    object_=email, annotation=IdentityServiceV1BindEmailRequest, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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

    async def verifycontact(
        self,
        *,
        phone: typing.Optional[IdentityServiceV1PhoneVerification] = OMIT,
        email: typing.Optional[IdentityServiceV1EmailVerification] = OMIT,
        verification_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        验证手机号码/邮箱

        Parameters
        ----------
        phone : typing.Optional[IdentityServiceV1PhoneVerification]

        email : typing.Optional[IdentityServiceV1EmailVerification]

        verification_id : typing.Optional[str]
            服务端生成的验证码会话ID（可选）

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/me/contact/verify",
            method="POST",
            json={
                "phone": convert_and_respect_annotation_metadata(
                    object_=phone, annotation=IdentityServiceV1PhoneVerification, direction="write"
                ),
                "email": convert_and_respect_annotation_metadata(
                    object_=email, annotation=IdentityServiceV1EmailVerification, direction="write"
                ),
                "verificationId": verification_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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

    async def changepassword(
        self,
        *,
        old_password: typing.Optional[str] = OMIT,
        new_password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        修改用户密码

        Parameters
        ----------
        old_password : typing.Optional[str]
            旧密码

        new_password : typing.Optional[str]
            新密码

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/me/password",
            method="POST",
            json={
                "oldPassword": old_password,
                "newPassword": new_password,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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
