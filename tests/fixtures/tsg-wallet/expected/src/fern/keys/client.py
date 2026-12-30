

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawKeysClient, RawKeysClient


class KeysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawKeysClient
        """
        return self._raw_client

    def keys_controller_get_ca_chain(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Retrieves the CA chain for a given key. Only supported for keys with type `X509`

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.keys.keys_controller_get_ca_chain(
            id="id",
        )
        """
        _response = self._raw_client.keys_controller_get_ca_chain(id, request_options=request_options)
        return _response.data


class AsyncKeysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawKeysClient
        """
        return self._raw_client

    async def keys_controller_get_ca_chain(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Retrieves the CA chain for a given key. Only supported for keys with type `X509`

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.keys.keys_controller_get_ca_chain(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.keys_controller_get_ca_chain(id, request_options=request_options)
        return _response.data
