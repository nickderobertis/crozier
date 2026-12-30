

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.debug_info_response import DebugInfoResponse
from ..types.open_id_configuration import OpenIdConfiguration
from ..types.token_response import TokenResponse
from ..types.user_info_response import UserInfoResponse
from .raw_client import AsyncRawBdkIdentityproviderClient, RawBdkIdentityproviderClient


OMIT = typing.cast(typing.Any, ...)


class BdkIdentityproviderClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBdkIdentityproviderClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBdkIdentityproviderClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBdkIdentityproviderClient
        """
        return self._raw_client

    def wellknownconfiguration(self, *, request_options: typing.Optional[RequestOptions] = None) -> OpenIdConfiguration:
        """
        Returns the OpenID Connect discovery document.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OpenIdConfiguration
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_identityprovider.wellknownconfiguration()
        """
        _response = self._raw_client.wellknownconfiguration(request_options=request_options)
        return _response.data

    def authorize(
        self,
        *,
        response_type: typing.Optional[str] = None,
        client_id: typing.Optional[str] = None,
        redirect_uri: typing.Optional[str] = None,
        scope: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        nonce: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Shows the signin page for user selection.

        Parameters
        ----------
        response_type : typing.Optional[str]

        client_id : typing.Optional[str]

        redirect_uri : typing.Optional[str]

        scope : typing.Optional[str]

        state : typing.Optional[str]

        nonce : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_identityprovider.authorize()
        """
        _response = self._raw_client.authorize(
            response_type=response_type,
            client_id=client_id,
            redirect_uri=redirect_uri,
            scope=scope,
            state=state,
            nonce=nonce,
            request_options=request_options,
        )
        return _response.data

    def authorizecallback(
        self,
        *,
        email: typing.Optional[str] = None,
        password: typing.Optional[str] = None,
        response_type: typing.Optional[str] = None,
        client_id: typing.Optional[str] = None,
        redirect_uri: typing.Optional[str] = None,
        scope: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        nonce: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Handles the user selection and generates authorization code.

        Parameters
        ----------
        email : typing.Optional[str]

        password : typing.Optional[str]

        response_type : typing.Optional[str]

        client_id : typing.Optional[str]

        redirect_uri : typing.Optional[str]

        scope : typing.Optional[str]

        state : typing.Optional[str]

        nonce : typing.Optional[str]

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
        client.bdk_identityprovider.authorizecallback()
        """
        _response = self._raw_client.authorizecallback(
            email=email,
            password=password,
            response_type=response_type,
            client_id=client_id,
            redirect_uri=redirect_uri,
            scope=scope,
            state=state,
            nonce=nonce,
            request_options=request_options,
        )
        return _response.data

    def token(
        self,
        *,
        grant_type: typing.Optional[str] = OMIT,
        client_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        code: typing.Optional[str] = OMIT,
        redirect_uri: typing.Optional[str] = OMIT,
        refresh_token: typing.Optional[str] = OMIT,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TokenResponse:
        """
        Issues tokens for various grant types.

        Parameters
        ----------
        grant_type : typing.Optional[str]

        client_id : typing.Optional[str]

        client_secret : typing.Optional[str]

        code : typing.Optional[str]

        redirect_uri : typing.Optional[str]

        refresh_token : typing.Optional[str]

        username : typing.Optional[str]

        password : typing.Optional[str]

        scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_identityprovider.token()
        """
        _response = self._raw_client.token(
            grant_type=grant_type,
            client_id=client_id,
            client_secret=client_secret,
            code=code,
            redirect_uri=redirect_uri,
            refresh_token=refresh_token,
            username=username,
            password=password,
            scope=scope,
            request_options=request_options,
        )
        return _response.data

    def userinfo(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserInfoResponse:
        """
        Returns information about the authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserInfoResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_identityprovider.userinfo()
        """
        _response = self._raw_client.userinfo(request_options=request_options)
        return _response.data

    def logout(
        self,
        *,
        id_token_hint: typing.Optional[str] = None,
        post_logout_redirect_uri: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Handles user logout.

        Parameters
        ----------
        id_token_hint : typing.Optional[str]

        post_logout_redirect_uri : typing.Optional[str]

        state : typing.Optional[str]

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
        client.bdk_identityprovider.logout()
        """
        _response = self._raw_client.logout(
            id_token_hint=id_token_hint,
            post_logout_redirect_uri=post_logout_redirect_uri,
            state=state,
            request_options=request_options,
        )
        return _response.data

    def debuginfo(self, *, request_options: typing.Optional[RequestOptions] = None) -> DebugInfoResponse:
        """
        Returns debug information about the identity provider configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DebugInfoResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_identityprovider.debuginfo()
        """
        _response = self._raw_client.debuginfo(request_options=request_options)
        return _response.data


class AsyncBdkIdentityproviderClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBdkIdentityproviderClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBdkIdentityproviderClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBdkIdentityproviderClient
        """
        return self._raw_client

    async def wellknownconfiguration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OpenIdConfiguration:
        """
        Returns the OpenID Connect discovery document.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OpenIdConfiguration
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_identityprovider.wellknownconfiguration()


        asyncio.run(main())
        """
        _response = await self._raw_client.wellknownconfiguration(request_options=request_options)
        return _response.data

    async def authorize(
        self,
        *,
        response_type: typing.Optional[str] = None,
        client_id: typing.Optional[str] = None,
        redirect_uri: typing.Optional[str] = None,
        scope: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        nonce: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Shows the signin page for user selection.

        Parameters
        ----------
        response_type : typing.Optional[str]

        client_id : typing.Optional[str]

        redirect_uri : typing.Optional[str]

        scope : typing.Optional[str]

        state : typing.Optional[str]

        nonce : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_identityprovider.authorize()


        asyncio.run(main())
        """
        _response = await self._raw_client.authorize(
            response_type=response_type,
            client_id=client_id,
            redirect_uri=redirect_uri,
            scope=scope,
            state=state,
            nonce=nonce,
            request_options=request_options,
        )
        return _response.data

    async def authorizecallback(
        self,
        *,
        email: typing.Optional[str] = None,
        password: typing.Optional[str] = None,
        response_type: typing.Optional[str] = None,
        client_id: typing.Optional[str] = None,
        redirect_uri: typing.Optional[str] = None,
        scope: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        nonce: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Handles the user selection and generates authorization code.

        Parameters
        ----------
        email : typing.Optional[str]

        password : typing.Optional[str]

        response_type : typing.Optional[str]

        client_id : typing.Optional[str]

        redirect_uri : typing.Optional[str]

        scope : typing.Optional[str]

        state : typing.Optional[str]

        nonce : typing.Optional[str]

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
            await client.bdk_identityprovider.authorizecallback()


        asyncio.run(main())
        """
        _response = await self._raw_client.authorizecallback(
            email=email,
            password=password,
            response_type=response_type,
            client_id=client_id,
            redirect_uri=redirect_uri,
            scope=scope,
            state=state,
            nonce=nonce,
            request_options=request_options,
        )
        return _response.data

    async def token(
        self,
        *,
        grant_type: typing.Optional[str] = OMIT,
        client_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        code: typing.Optional[str] = OMIT,
        redirect_uri: typing.Optional[str] = OMIT,
        refresh_token: typing.Optional[str] = OMIT,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        scope: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TokenResponse:
        """
        Issues tokens for various grant types.

        Parameters
        ----------
        grant_type : typing.Optional[str]

        client_id : typing.Optional[str]

        client_secret : typing.Optional[str]

        code : typing.Optional[str]

        redirect_uri : typing.Optional[str]

        refresh_token : typing.Optional[str]

        username : typing.Optional[str]

        password : typing.Optional[str]

        scope : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_identityprovider.token()


        asyncio.run(main())
        """
        _response = await self._raw_client.token(
            grant_type=grant_type,
            client_id=client_id,
            client_secret=client_secret,
            code=code,
            redirect_uri=redirect_uri,
            refresh_token=refresh_token,
            username=username,
            password=password,
            scope=scope,
            request_options=request_options,
        )
        return _response.data

    async def userinfo(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserInfoResponse:
        """
        Returns information about the authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserInfoResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_identityprovider.userinfo()


        asyncio.run(main())
        """
        _response = await self._raw_client.userinfo(request_options=request_options)
        return _response.data

    async def logout(
        self,
        *,
        id_token_hint: typing.Optional[str] = None,
        post_logout_redirect_uri: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Handles user logout.

        Parameters
        ----------
        id_token_hint : typing.Optional[str]

        post_logout_redirect_uri : typing.Optional[str]

        state : typing.Optional[str]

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
            await client.bdk_identityprovider.logout()


        asyncio.run(main())
        """
        _response = await self._raw_client.logout(
            id_token_hint=id_token_hint,
            post_logout_redirect_uri=post_logout_redirect_uri,
            state=state,
            request_options=request_options,
        )
        return _response.data

    async def debuginfo(self, *, request_options: typing.Optional[RequestOptions] = None) -> DebugInfoResponse:
        """
        Returns debug information about the identity provider configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DebugInfoResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_identityprovider.debuginfo()


        asyncio.run(main())
        """
        _response = await self._raw_client.debuginfo(request_options=request_options)
        return _response.data
