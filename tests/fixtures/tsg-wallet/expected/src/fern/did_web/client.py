

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.did_document_dto import DidDocumentDto
from .raw_client import AsyncRawDidWebClient, RawDidWebClient


class DidWebClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDidWebClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDidWebClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDidWebClient
        """
        return self._raw_client

    def did_web_controller_get_did(self, *, request_options: typing.Optional[RequestOptions] = None) -> DidDocumentDto:
        """
        Retrieves the public DID document on the well-known address for this wallet

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DidDocumentDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.did_web.did_web_controller_get_did()
        """
        _response = self._raw_client.did_web_controller_get_did(request_options=request_options)
        return _response.data


class AsyncDidWebClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDidWebClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDidWebClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDidWebClient
        """
        return self._raw_client

    async def did_web_controller_get_did(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DidDocumentDto:
        """
        Retrieves the public DID document on the well-known address for this wallet

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DidDocumentDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.did_web.did_web_controller_get_did()


        asyncio.run(main())
        """
        _response = await self._raw_client.did_web_controller_get_did(request_options=request_options)
        return _response.data
