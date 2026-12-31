

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAdminClient, RawAdminClient
from .types.get_api_auth_admin_token_status_response import GetApiAuthAdminTokenStatusResponse
from .types.post_api_auth_admin_token_login_response import PostApiAuthAdminTokenLoginResponse


OMIT = typing.cast(typing.Any, ...)


class AdminClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAdminClient
        """
        return self._raw_client

    def exchange_the_admin_token_for_a_session_cookie(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PostApiAuthAdminTokenLoginResponse:
        """
        Constant-time compares the supplied token against `AUDITOR_ADMIN_TOKEN`
        and, on a match, sets `pt_admin_token` — HttpOnly, `SameSite=strict`,
        `Secure` over HTTPS, 8-hour max-age. Every route that accepts the
        `X-Auditor-Admin-Token` header accepts this cookie instead.

        Exempt from the non-local admin gate (it is how a caller obtains the
        cookie), but same-origin is still required. Rate-limited to 5 attempts
        per minute per client, with an IP-independent backstop of 100 failed
        attempts per 15 minutes.

        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiAuthAdminTokenLoginResponse
            Cookie set.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.admin.exchange_the_admin_token_for_a_session_cookie(
            token="token",
        )
        """
        _response = self._raw_client.exchange_the_admin_token_for_a_session_cookie(
            token=token, request_options=request_options
        )
        return _response.data

    def clear_the_admin_token_session_cookie(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Server-side counterpart to login — the cookie is HttpOnly, so JavaScript
        cannot delete it. Same-origin required.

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.admin.clear_the_admin_token_session_cookie()
        """
        _response = self._raw_client.clear_the_admin_token_session_cookie(request_options=request_options)
        return _response.data

    def read_admin_token_and_unlock_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiAuthAdminTokenStatusResponse:
        """
        Never returns the token itself.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiAuthAdminTokenStatusResponse
            Session state.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.admin.read_admin_token_and_unlock_status()
        """
        _response = self._raw_client.read_admin_token_and_unlock_status(request_options=request_options)
        return _response.data

    def reset_application_data(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Wipes every tracked app and snapshot. Settings (focus, AI provider, feature flags) are preserved.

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.admin.reset_application_data()
        """
        _response = self._raw_client.reset_application_data(request_options=request_options)
        return _response.data

    def full_start_over_flow(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Wipes all data including settings and routes the user back to onboarding. Stronger than `/api/reset`.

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.admin.full_start_over_flow()
        """
        _response = self._raw_client.full_start_over_flow(request_options=request_options)
        return _response.data


class AsyncAdminClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAdminClient
        """
        return self._raw_client

    async def exchange_the_admin_token_for_a_session_cookie(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PostApiAuthAdminTokenLoginResponse:
        """
        Constant-time compares the supplied token against `AUDITOR_ADMIN_TOKEN`
        and, on a match, sets `pt_admin_token` — HttpOnly, `SameSite=strict`,
        `Secure` over HTTPS, 8-hour max-age. Every route that accepts the
        `X-Auditor-Admin-Token` header accepts this cookie instead.

        Exempt from the non-local admin gate (it is how a caller obtains the
        cookie), but same-origin is still required. Rate-limited to 5 attempts
        per minute per client, with an IP-independent backstop of 100 failed
        attempts per 15 minutes.

        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiAuthAdminTokenLoginResponse
            Cookie set.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.admin.exchange_the_admin_token_for_a_session_cookie(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.exchange_the_admin_token_for_a_session_cookie(
            token=token, request_options=request_options
        )
        return _response.data

    async def clear_the_admin_token_session_cookie(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Server-side counterpart to login — the cookie is HttpOnly, so JavaScript
        cannot delete it. Same-origin required.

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.admin.clear_the_admin_token_session_cookie()


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_the_admin_token_session_cookie(request_options=request_options)
        return _response.data

    async def read_admin_token_and_unlock_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiAuthAdminTokenStatusResponse:
        """
        Never returns the token itself.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiAuthAdminTokenStatusResponse
            Session state.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.admin.read_admin_token_and_unlock_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_admin_token_and_unlock_status(request_options=request_options)
        return _response.data

    async def reset_application_data(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Wipes every tracked app and snapshot. Settings (focus, AI provider, feature flags) are preserved.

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.admin.reset_application_data()


        asyncio.run(main())
        """
        _response = await self._raw_client.reset_application_data(request_options=request_options)
        return _response.data

    async def full_start_over_flow(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Wipes all data including settings and routes the user back to onboarding. Stronger than `/api/reset`.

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.admin.full_start_over_flow()


        asyncio.run(main())
        """
        _response = await self._raw_client.full_start_over_flow(request_options=request_options)
        return _response.data
