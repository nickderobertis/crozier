

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.htc_token import HtcToken
from ..types.json_web_key_set import JsonWebKeySet
from ..types.o_auth2token import OAuth2Token
from .raw_client import AsyncRawTokenResourceClient, RawTokenResourceClient
from .types.get_auth_whoami_response import GetAuthWhoamiResponse


class TokenResourceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTokenResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTokenResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTokenResourceClient
        """
        return self._raw_client

    def get_jwks(self, *, request_options: typing.Optional[RequestOptions] = None) -> JsonWebKeySet:
        """
        This endpoint will get the public keys used to verify JWT

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JsonWebKeySet
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.token_resource.get_jwks()
        """
        _response = self._raw_client.get_jwks(request_options=request_options)
        return _response.data

    def get_jwt_token(self, *, request_options: typing.Optional[RequestOptions] = None) -> HtcToken:
        """
        This endpoint will get a JWT token given an API key

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcToken
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.token_resource.get_jwt_token()
        """
        _response = self._raw_client.get_jwt_token(request_options=request_options)
        return _response.data

    def get_jwt_token_payload(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        This endpoint will get a JWT token payload given a bearer token.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.token_resource.get_jwt_token_payload()
        """
        _response = self._raw_client.get_jwt_token_payload(request_options=request_options)
        return _response.data

    def get_rescale_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetAuthWhoamiResponse:
        """
        This endpoint will get Rescale user information given a Rescale API key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAuthWhoamiResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.token_resource.get_rescale_user()
        """
        _response = self._raw_client.get_rescale_user(request_options=request_options)
        return _response.data

    def get_o_auth_access_token(self, *, request_options: typing.Optional[RequestOptions] = None) -> OAuth2Token:
        """
        This endpoint will get an OAuth access token

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuth2Token
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.token_resource.get_o_auth_access_token()
        """
        _response = self._raw_client.get_o_auth_access_token(request_options=request_options)
        return _response.data


class AsyncTokenResourceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTokenResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTokenResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTokenResourceClient
        """
        return self._raw_client

    async def get_jwks(self, *, request_options: typing.Optional[RequestOptions] = None) -> JsonWebKeySet:
        """
        This endpoint will get the public keys used to verify JWT

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JsonWebKeySet
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.token_resource.get_jwks()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_jwks(request_options=request_options)
        return _response.data

    async def get_jwt_token(self, *, request_options: typing.Optional[RequestOptions] = None) -> HtcToken:
        """
        This endpoint will get a JWT token given an API key

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcToken
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.token_resource.get_jwt_token()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_jwt_token(request_options=request_options)
        return _response.data

    async def get_jwt_token_payload(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        This endpoint will get a JWT token payload given a bearer token.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.token_resource.get_jwt_token_payload()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_jwt_token_payload(request_options=request_options)
        return _response.data

    async def get_rescale_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAuthWhoamiResponse:
        """
        This endpoint will get Rescale user information given a Rescale API key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAuthWhoamiResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.token_resource.get_rescale_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_rescale_user(request_options=request_options)
        return _response.data

    async def get_o_auth_access_token(self, *, request_options: typing.Optional[RequestOptions] = None) -> OAuth2Token:
        """
        This endpoint will get an OAuth access token

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuth2Token
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.token_resource.get_o_auth_access_token()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_o_auth_access_token(request_options=request_options)
        return _response.data
