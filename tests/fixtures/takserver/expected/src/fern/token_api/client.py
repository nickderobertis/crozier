

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_list_token_result import ApiResponseListTokenResult
from .raw_client import AsyncRawTokenApiClient, RawTokenApiClient


class TokenApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTokenApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTokenApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTokenApiClient
        """
        return self._raw_client

    def get_all(
        self, *, expired: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListTokenResult:
        """
        Parameters
        ----------
        expired : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListTokenResult
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.token_api.get_all()
        """
        _response = self._raw_client.get_all(expired=expired, request_options=request_options)
        return _response.data

    def revoke_token(self, token: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.token_api.revoke_token(
            token="token",
        )
        """
        _response = self._raw_client.revoke_token(token, request_options=request_options)
        return _response.data

    def revoke_tokens(self, tokens: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        tokens : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.token_api.revoke_tokens(
            tokens="tokens",
        )
        """
        _response = self._raw_client.revoke_tokens(tokens, request_options=request_options)
        return _response.data


class AsyncTokenApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTokenApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTokenApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTokenApiClient
        """
        return self._raw_client

    async def get_all(
        self, *, expired: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListTokenResult:
        """
        Parameters
        ----------
        expired : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListTokenResult
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.token_api.get_all()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all(expired=expired, request_options=request_options)
        return _response.data

    async def revoke_token(self, token: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.token_api.revoke_token(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke_token(token, request_options=request_options)
        return _response.data

    async def revoke_tokens(self, tokens: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        tokens : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.token_api.revoke_tokens(
                tokens="tokens",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke_tokens(tokens, request_options=request_options)
        return _response.data
