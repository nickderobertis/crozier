

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.too_many_requests_error import TooManyRequestsError
from .types.get_session_response import GetSessionResponse
from .types.send_otp_request_type import SendOtpRequestType
from .types.send_otp_response import SendOtpResponse
from .types.sign_out_response import SignOutResponse
from .types.verify_otp_response import VerifyOtpResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAuthenticationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def send_otp(
        self, *, email: str, type: SendOtpRequestType, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SendOtpResponse]:
        """
        Emails a one-time password to the given address.

        Authentication is handled by **Better Auth**, mounted at `/api/v1/auth`. Its endpoints return
        Better Auth's own payloads — they are **not** wrapped in the `{ success, message, data }`
        envelope the rest of this API uses.

        Rate limited to 3 requests per minute per IP.

        Parameters
        ----------
        email : str

        type : SendOtpRequestType
            Required. Use `sign-in` for the login flow — that is what the VeriWorkly
            dashboard sends.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SendOtpResponse]
            OTP sent. Returns `{ "success": true }` whether or not the address maps to an existing
            account, so this endpoint cannot be used to enumerate registered emails.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/auth/email-otp/send-verification-otp",
            method="POST",
            json={
                "email": email,
                "type": type,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SendOtpResponse,
                    parse_obj_as(
                        type_=SendOtpResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def verify_otp(
        self, *, email: str, otp: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VerifyOtpResponse]:
        """
        Exchanges a valid OTP for a session. On success the session cookie is set via `Set-Cookie`
        and the session token plus the user record are returned.

        A user is created automatically on first sign-in. Codes expire after 5 minutes and allow 3
        attempts by default. This endpoint returns Better Auth's payload, not the
        `{ success, message, data }` envelope.

        Rate limited to 20 requests per minute per IP — the default for `/api/v1/auth/*`. (A tighter
        5/minute rule exists in configuration but targets `/email-otp/verify-otp`, a path this Better
        Auth version does not expose, so it never applies.)

        Parameters
        ----------
        email : str

        otp : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VerifyOtpResponse]
            OTP verified. Sets the session cookie and returns the session token and user.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/auth/sign-in/email-otp",
            method="POST",
            json={
                "email": email,
                "otp": otp,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerifyOtpResponse,
                    parse_obj_as(
                        type_=VerifyOtpResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_session(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Optional[GetSessionResponse]]:
        """
        Returns the active session and its user, based on the request's session cookie. Returns
        `null` rather than an error when no valid session cookie is present.

        This endpoint returns Better Auth's payload, not the `{ success, message, data }` envelope.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Optional[GetSessionResponse]]
            The active `{ session, user }` pair, or `null` when the caller has no valid session.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/auth/get-session",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[GetSessionResponse],
                    parse_obj_as(
                        type_=typing.Optional[GetSessionResponse],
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

    def sign_out(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[SignOutResponse]:
        """
        Revokes the current session and clears the session cookie. Also flushes the server-side
        session cache for that cookie.

        This endpoint returns Better Auth's payload, not the `{ success, message, data }` envelope.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignOutResponse]
            Signed out. Clears the session cookie.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/auth/sign-out",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignOutResponse,
                    parse_obj_as(
                        type_=SignOutResponse,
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


class AsyncRawAuthenticationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def send_otp(
        self, *, email: str, type: SendOtpRequestType, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SendOtpResponse]:
        """
        Emails a one-time password to the given address.

        Authentication is handled by **Better Auth**, mounted at `/api/v1/auth`. Its endpoints return
        Better Auth's own payloads — they are **not** wrapped in the `{ success, message, data }`
        envelope the rest of this API uses.

        Rate limited to 3 requests per minute per IP.

        Parameters
        ----------
        email : str

        type : SendOtpRequestType
            Required. Use `sign-in` for the login flow — that is what the VeriWorkly
            dashboard sends.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SendOtpResponse]
            OTP sent. Returns `{ "success": true }` whether or not the address maps to an existing
            account, so this endpoint cannot be used to enumerate registered emails.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/auth/email-otp/send-verification-otp",
            method="POST",
            json={
                "email": email,
                "type": type,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SendOtpResponse,
                    parse_obj_as(
                        type_=SendOtpResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def verify_otp(
        self, *, email: str, otp: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VerifyOtpResponse]:
        """
        Exchanges a valid OTP for a session. On success the session cookie is set via `Set-Cookie`
        and the session token plus the user record are returned.

        A user is created automatically on first sign-in. Codes expire after 5 minutes and allow 3
        attempts by default. This endpoint returns Better Auth's payload, not the
        `{ success, message, data }` envelope.

        Rate limited to 20 requests per minute per IP — the default for `/api/v1/auth/*`. (A tighter
        5/minute rule exists in configuration but targets `/email-otp/verify-otp`, a path this Better
        Auth version does not expose, so it never applies.)

        Parameters
        ----------
        email : str

        otp : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VerifyOtpResponse]
            OTP verified. Sets the session cookie and returns the session token and user.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/auth/sign-in/email-otp",
            method="POST",
            json={
                "email": email,
                "otp": otp,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerifyOtpResponse,
                    parse_obj_as(
                        type_=VerifyOtpResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_session(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Optional[GetSessionResponse]]:
        """
        Returns the active session and its user, based on the request's session cookie. Returns
        `null` rather than an error when no valid session cookie is present.

        This endpoint returns Better Auth's payload, not the `{ success, message, data }` envelope.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Optional[GetSessionResponse]]
            The active `{ session, user }` pair, or `null` when the caller has no valid session.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/auth/get-session",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[GetSessionResponse],
                    parse_obj_as(
                        type_=typing.Optional[GetSessionResponse],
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

    async def sign_out(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SignOutResponse]:
        """
        Revokes the current session and clears the session cookie. Also flushes the server-side
        session cache for that cookie.

        This endpoint returns Better Auth's payload, not the `{ success, message, data }` envelope.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignOutResponse]
            Signed out. Clears the session cookie.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/auth/sign-out",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignOutResponse,
                    parse_obj_as(
                        type_=SignOutResponse,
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
