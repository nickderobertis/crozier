

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawEmbedTokensClient, RawEmbedTokensClient
from .types.create_embed_token_response import CreateEmbedTokenResponse


OMIT = typing.cast(typing.Any, ...)


class EmbedTokensClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEmbedTokensClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEmbedTokensClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEmbedTokensClient
        """
        return self._raw_client

    def create_embed_token(
        self, *, link_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateEmbedTokenResponse:
        """
        Create a new embed token for the referral link.

        Parameters
        ----------
        link_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateEmbedTokenResponse
            The created public embed token.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.embed_tokens.create_embed_token(
            link_id="linkId",
        )
        """
        _response = self._raw_client.create_embed_token(link_id=link_id, request_options=request_options)
        return _response.data


class AsyncEmbedTokensClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEmbedTokensClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEmbedTokensClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEmbedTokensClient
        """
        return self._raw_client

    async def create_embed_token(
        self, *, link_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateEmbedTokenResponse:
        """
        Create a new embed token for the referral link.

        Parameters
        ----------
        link_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateEmbedTokenResponse
            The created public embed token.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.embed_tokens.create_embed_token(
                link_id="linkId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_embed_token(link_id=link_id, request_options=request_options)
        return _response.data
