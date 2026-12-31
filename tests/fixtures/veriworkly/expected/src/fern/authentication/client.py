

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAuthenticationClient, RawAuthenticationClient
from .types.get_session_response import GetSessionResponse
from .types.send_otp_request_type import SendOtpRequestType
from .types.send_otp_response import SendOtpResponse
from .types.sign_out_response import SignOutResponse
from .types.verify_otp_response import VerifyOtpResponse


OMIT = typing.cast(typing.Any, ...)


class AuthenticationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthenticationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthenticationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthenticationClient
        """
        return self._raw_client

    def send_otp(
        self, *, email: str, type: SendOtpRequestType, request_options: typing.Optional[RequestOptions] = None
    ) -> SendOtpResponse:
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
        SendOtpResponse
            OTP sent. Returns `{ "success": true }` whether or not the address maps to an existing
            account, so this endpoint cannot be used to enumerate registered emails.

        Examples
        --------
        from fern.authentication import SendOtpRequestType

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authentication.send_otp(
            email="user@example.com",
            type=SendOtpRequestType.SIGN_IN,
        )
        """
        _response = self._raw_client.send_otp(email=email, type=type, request_options=request_options)
        return _response.data

    def verify_otp(
        self, *, email: str, otp: str, request_options: typing.Optional[RequestOptions] = None
    ) -> VerifyOtpResponse:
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
        VerifyOtpResponse
            OTP verified. Sets the session cookie and returns the session token and user.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authentication.verify_otp(
            email="user@example.com",
            otp="123456",
        )
        """
        _response = self._raw_client.verify_otp(email=email, otp=otp, request_options=request_options)
        return _response.data

    def get_session(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[GetSessionResponse]:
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
        typing.Optional[GetSessionResponse]
            The active `{ session, user }` pair, or `null` when the caller has no valid session.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authentication.get_session()
        """
        _response = self._raw_client.get_session(request_options=request_options)
        return _response.data

    def sign_out(self, *, request_options: typing.Optional[RequestOptions] = None) -> SignOutResponse:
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
        SignOutResponse
            Signed out. Clears the session cookie.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.authentication.sign_out()
        """
        _response = self._raw_client.sign_out(request_options=request_options)
        return _response.data


class AsyncAuthenticationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthenticationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthenticationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthenticationClient
        """
        return self._raw_client

    async def send_otp(
        self, *, email: str, type: SendOtpRequestType, request_options: typing.Optional[RequestOptions] = None
    ) -> SendOtpResponse:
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
        SendOtpResponse
            OTP sent. Returns `{ "success": true }` whether or not the address maps to an existing
            account, so this endpoint cannot be used to enumerate registered emails.

        Examples
        --------
        import asyncio

        from fern.authentication import SendOtpRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.send_otp(
                email="user@example.com",
                type=SendOtpRequestType.SIGN_IN,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_otp(email=email, type=type, request_options=request_options)
        return _response.data

    async def verify_otp(
        self, *, email: str, otp: str, request_options: typing.Optional[RequestOptions] = None
    ) -> VerifyOtpResponse:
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
        VerifyOtpResponse
            OTP verified. Sets the session cookie and returns the session token and user.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.verify_otp(
                email="user@example.com",
                otp="123456",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.verify_otp(email=email, otp=otp, request_options=request_options)
        return _response.data

    async def get_session(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[GetSessionResponse]:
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
        typing.Optional[GetSessionResponse]
            The active `{ session, user }` pair, or `null` when the caller has no valid session.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.get_session()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_session(request_options=request_options)
        return _response.data

    async def sign_out(self, *, request_options: typing.Optional[RequestOptions] = None) -> SignOutResponse:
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
        SignOutResponse
            Signed out. Clears the session cookie.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.authentication.sign_out()


        asyncio.run(main())
        """
        _response = await self._raw_client.sign_out(request_options=request_options)
        return _response.data
