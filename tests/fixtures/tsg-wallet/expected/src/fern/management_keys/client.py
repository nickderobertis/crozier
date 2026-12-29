

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.key_info_dto import KeyInfoDto
from ..types.key_type import KeyType
from .raw_client import AsyncRawManagementKeysClient, RawManagementKeysClient
from .types.keys_management_controller_get_keys_request_order import KeysManagementControllerGetKeysRequestOrder


OMIT = typing.cast(typing.Any, ...)


class ManagementKeysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManagementKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManagementKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManagementKeysClient
        """
        return self._raw_client

    def keys_management_controller_get_keys(
        self,
        *,
        order: typing.Optional[KeysManagementControllerGetKeysRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[KeyInfoDto]:
        """
        Retrieves all keys registered for this wallet

        Parameters
        ----------
        order : typing.Optional[KeysManagementControllerGetKeysRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[KeyInfoDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_keys.keys_management_controller_get_keys()
        """
        _response = self._raw_client.keys_management_controller_get_keys(
            order=order, order_by=order_by, page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    def keys_management_controller_add_key(
        self,
        *,
        type: KeyType,
        id: str,
        default: bool,
        existing_key: typing.Optional[str] = OMIT,
        existing_certificate: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KeyInfoDto:
        """
        Generates a new key based on the provided configuration

        Parameters
        ----------
        type : KeyType

        id : str

        default : bool

        existing_key : typing.Optional[str]

        existing_certificate : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeyInfoDto


        Examples
        --------
        from fern import FernApi, KeyType

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_keys.keys_management_controller_add_key(
            type=KeyType.ED_DSA,
            id="b86483f3-3792-4a54-b11e-f1c6face9935",
            default=False,
        )
        """
        _response = self._raw_client.keys_management_controller_add_key(
            type=type,
            id=id,
            default=default,
            existing_key=existing_key,
            existing_certificate=existing_certificate,
            request_options=request_options,
        )
        return _response.data

    def keys_management_controller_get_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> KeyInfoDto:
        """
        Retrieves key information of a specific key within this wallet

        Parameters
        ----------
        key_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeyInfoDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_keys.keys_management_controller_get_key(
            key_id="keyId",
        )
        """
        _response = self._raw_client.keys_management_controller_get_key(key_id, request_options=request_options)
        return _response.data

    def keys_management_controller_delete_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an existing key within this wallet

        Parameters
        ----------
        key_id : str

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
        client.management_keys.keys_management_controller_delete_key(
            key_id="keyId",
        )
        """
        _response = self._raw_client.keys_management_controller_delete_key(key_id, request_options=request_options)
        return _response.data

    def keys_management_controller_set_default_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Sets the provided key as default key within this wallet, will remove the default key flag for other keys in this wallet

        Parameters
        ----------
        key_id : str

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
        client.management_keys.keys_management_controller_set_default_key(
            key_id="keyId",
        )
        """
        _response = self._raw_client.keys_management_controller_set_default_key(key_id, request_options=request_options)
        return _response.data


class AsyncManagementKeysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManagementKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManagementKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManagementKeysClient
        """
        return self._raw_client

    async def keys_management_controller_get_keys(
        self,
        *,
        order: typing.Optional[KeysManagementControllerGetKeysRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[KeyInfoDto]:
        """
        Retrieves all keys registered for this wallet

        Parameters
        ----------
        order : typing.Optional[KeysManagementControllerGetKeysRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[KeyInfoDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_keys.keys_management_controller_get_keys()


        asyncio.run(main())
        """
        _response = await self._raw_client.keys_management_controller_get_keys(
            order=order, order_by=order_by, page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    async def keys_management_controller_add_key(
        self,
        *,
        type: KeyType,
        id: str,
        default: bool,
        existing_key: typing.Optional[str] = OMIT,
        existing_certificate: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KeyInfoDto:
        """
        Generates a new key based on the provided configuration

        Parameters
        ----------
        type : KeyType

        id : str

        default : bool

        existing_key : typing.Optional[str]

        existing_certificate : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeyInfoDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, KeyType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_keys.keys_management_controller_add_key(
                type=KeyType.ED_DSA,
                id="b86483f3-3792-4a54-b11e-f1c6face9935",
                default=False,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.keys_management_controller_add_key(
            type=type,
            id=id,
            default=default,
            existing_key=existing_key,
            existing_certificate=existing_certificate,
            request_options=request_options,
        )
        return _response.data

    async def keys_management_controller_get_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> KeyInfoDto:
        """
        Retrieves key information of a specific key within this wallet

        Parameters
        ----------
        key_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeyInfoDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_keys.keys_management_controller_get_key(
                key_id="keyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.keys_management_controller_get_key(key_id, request_options=request_options)
        return _response.data

    async def keys_management_controller_delete_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an existing key within this wallet

        Parameters
        ----------
        key_id : str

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
            await client.management_keys.keys_management_controller_delete_key(
                key_id="keyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.keys_management_controller_delete_key(
            key_id, request_options=request_options
        )
        return _response.data

    async def keys_management_controller_set_default_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Sets the provided key as default key within this wallet, will remove the default key flag for other keys in this wallet

        Parameters
        ----------
        key_id : str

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
            await client.management_keys.keys_management_controller_set_default_key(
                key_id="keyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.keys_management_controller_set_default_key(
            key_id, request_options=request_options
        )
        return _response.data
