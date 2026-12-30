

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawStorageClient, RawStorageClient


class StorageClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStorageClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStorageClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStorageClient
        """
        return self._raw_client

    def get_storage_storagekey(
        self, storagekey: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Get JSON blob stored for this storage key

        Parameters
        ----------
        storagekey : str
            Storage key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            JSON blob

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.storage.get_storage_storagekey(
            storagekey="storagekey",
        )
        """
        _response = self._raw_client.get_storage_storagekey(storagekey, request_options=request_options)
        return _response.data

    def put_storage_storagekey(
        self, storagekey: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Save JSON blob for this storage key

        Parameters
        ----------
        storagekey : str
            Storage key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            JSON blob that was persisted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.storage.put_storage_storagekey(
            storagekey="storagekey",
        )
        """
        _response = self._raw_client.put_storage_storagekey(storagekey, request_options=request_options)
        return _response.data

    def delete_storage_storagekey(
        self, storagekey: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete JSON blob for this storage key

        Parameters
        ----------
        storagekey : str
            Storage key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.storage.delete_storage_storagekey(
            storagekey="storagekey",
        )
        """
        _response = self._raw_client.delete_storage_storagekey(storagekey, request_options=request_options)
        return _response.data


class AsyncStorageClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStorageClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStorageClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStorageClient
        """
        return self._raw_client

    async def get_storage_storagekey(
        self, storagekey: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Get JSON blob stored for this storage key

        Parameters
        ----------
        storagekey : str
            Storage key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            JSON blob

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.storage.get_storage_storagekey(
                storagekey="storagekey",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_storage_storagekey(storagekey, request_options=request_options)
        return _response.data

    async def put_storage_storagekey(
        self, storagekey: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Save JSON blob for this storage key

        Parameters
        ----------
        storagekey : str
            Storage key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            JSON blob that was persisted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.storage.put_storage_storagekey(
                storagekey="storagekey",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_storage_storagekey(storagekey, request_options=request_options)
        return _response.data

    async def delete_storage_storagekey(
        self, storagekey: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete JSON blob for this storage key

        Parameters
        ----------
        storagekey : str
            Storage key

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.storage.delete_storage_storagekey(
                storagekey="storagekey",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_storage_storagekey(storagekey, request_options=request_options)
        return _response.data
