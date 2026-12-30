

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.add_key_response import AddKeyResponse
from ..types.get_all_keys_response import GetAllKeysResponse
from ..types.key import Key
from .raw_client import AsyncRawKeysClient, RawKeysClient


OMIT = typing.cast(typing.Any, ...)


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

    def get_all_keys(
        self, address: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllKeysResponse:
        """
        Parameters
        ----------
        address : str
            ID of address

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllKeysResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.keys.get_all_keys(
            address="address",
        )
        """
        _response = self._raw_client.get_all_keys(address, request_options=request_options)
        return _response.data

    def add_key(
        self,
        address: str,
        *,
        name: str,
        read: bool,
        write: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AddKeyResponse:
        """
        Parameters
        ----------
        address : str
            ID of address

        name : str

        read : bool

        write : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddKeyResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.keys.add_key(
            address="address",
            name="name",
            read=True,
            write=True,
        )
        """
        _response = self._raw_client.add_key(
            address, name=name, read=read, write=write, request_options=request_options
        )
        return _response.data

    def get_key(self, address: str, key: str, *, request_options: typing.Optional[RequestOptions] = None) -> Key:
        """
        Parameters
        ----------
        address : str
            ID of address

        key : str
            ID of key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Key
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.keys.get_key(
            address="address",
            key="key",
        )
        """
        _response = self._raw_client.get_key(address, key, request_options=request_options)
        return _response.data

    def update_key(
        self,
        address: str,
        key: str,
        *,
        name: str,
        read: bool,
        write: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Key:
        """
        Parameters
        ----------
        address : str
            ID of address

        key : str
            ID of key

        name : str

        read : bool

        write : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Key
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.keys.update_key(
            address="address",
            key="key",
            name="name",
            read=True,
            write=True,
        )
        """
        _response = self._raw_client.update_key(
            address, key, name=name, read=read, write=write, request_options=request_options
        )
        return _response.data

    def delete_key(self, address: str, key: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        address : str
            ID of address

        key : str
            ID of key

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
        client.keys.delete_key(
            address="address",
            key="key",
        )
        """
        _response = self._raw_client.delete_key(address, key, request_options=request_options)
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

    async def get_all_keys(
        self, address: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllKeysResponse:
        """
        Parameters
        ----------
        address : str
            ID of address

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllKeysResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.keys.get_all_keys(
                address="address",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_keys(address, request_options=request_options)
        return _response.data

    async def add_key(
        self,
        address: str,
        *,
        name: str,
        read: bool,
        write: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AddKeyResponse:
        """
        Parameters
        ----------
        address : str
            ID of address

        name : str

        read : bool

        write : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddKeyResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.keys.add_key(
                address="address",
                name="name",
                read=True,
                write=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_key(
            address, name=name, read=read, write=write, request_options=request_options
        )
        return _response.data

    async def get_key(self, address: str, key: str, *, request_options: typing.Optional[RequestOptions] = None) -> Key:
        """
        Parameters
        ----------
        address : str
            ID of address

        key : str
            ID of key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Key
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.keys.get_key(
                address="address",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_key(address, key, request_options=request_options)
        return _response.data

    async def update_key(
        self,
        address: str,
        key: str,
        *,
        name: str,
        read: bool,
        write: bool,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Key:
        """
        Parameters
        ----------
        address : str
            ID of address

        key : str
            ID of key

        name : str

        read : bool

        write : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Key
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.keys.update_key(
                address="address",
                key="key",
                name="name",
                read=True,
                write=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_key(
            address, key, name=name, read=read, write=write, request_options=request_options
        )
        return _response.data

    async def delete_key(
        self, address: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        address : str
            ID of address

        key : str
            ID of key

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
            await client.keys.delete_key(
                address="address",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_key(address, key, request_options=request_options)
        return _response.data
