

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAuthenticationClient, RawAuthenticationClient
from .types.profile_response import ProfileResponse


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

    def login(self, *, return_to: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        return_to : str
            URL to redirect to after successful authentication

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
        )
        client.authentication.login(
            return_to="return_to",
        )
        """
        _response = self._raw_client.login(return_to=return_to, request_options=request_options)
        return _response.data

    def callback(
        self,
        *,
        code: str,
        state: str,
        session_state: typing.Optional[str] = None,
        iss: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        code : str
            Authorization code from the OpenID provider

        state : str
            State parameter for CSRF protection

        session_state : typing.Optional[str]
            Session state parameter from the OpenID provider

        iss : typing.Optional[str]
            Issuer identifier from the OpenID provider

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
        )
        client.authentication.callback(
            code="code",
            state="state",
        )
        """
        _response = self._raw_client.callback(
            code=code, state=state, session_state=session_state, iss=iss, request_options=request_options
        )
        return _response.data

    def logout(self, *, return_to: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        return_to : str
            URL to redirect to after logout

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
        )
        client.authentication.logout(
            return_to="return_to",
        )
        """
        _response = self._raw_client.logout(return_to=return_to, request_options=request_options)
        return _response.data

    def profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> ProfileResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileResponse
            User profile information

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.authentication.profile()
        """
        _response = self._raw_client.profile(request_options=request_options)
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

    async def login(self, *, return_to: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        return_to : str
            URL to redirect to after successful authentication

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
        )


        async def main() -> None:
            await client.authentication.login(
                return_to="return_to",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.login(return_to=return_to, request_options=request_options)
        return _response.data

    async def callback(
        self,
        *,
        code: str,
        state: str,
        session_state: typing.Optional[str] = None,
        iss: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        code : str
            Authorization code from the OpenID provider

        state : str
            State parameter for CSRF protection

        session_state : typing.Optional[str]
            Session state parameter from the OpenID provider

        iss : typing.Optional[str]
            Issuer identifier from the OpenID provider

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
        )


        async def main() -> None:
            await client.authentication.callback(
                code="code",
                state="state",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.callback(
            code=code, state=state, session_state=session_state, iss=iss, request_options=request_options
        )
        return _response.data

    async def logout(self, *, return_to: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        return_to : str
            URL to redirect to after logout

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
        )


        async def main() -> None:
            await client.authentication.logout(
                return_to="return_to",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.logout(return_to=return_to, request_options=request_options)
        return _response.data

    async def profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> ProfileResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfileResponse
            User profile information

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.profile(request_options=request_options)
        return _response.data
