

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawEntityManagementClient, RawEntityManagementClient


OMIT = typing.cast(typing.Any, ...)


class EntityManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEntityManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEntityManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEntityManagementClient
        """
        return self._raw_client

    def get_entity_ext_info(
        self, entity_type: str, entity_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        entity_type : str

        entity_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.entity_management.get_entity_ext_info(
            entity_type="entityType",
            entity_id="entityId",
        )
        """
        _response = self._raw_client.get_entity_ext_info(entity_type, entity_id, request_options=request_options)
        return _response.data

    def set_multiple_entity_ext_info_key_value(
        self,
        entity_type: str,
        entity_id: str,
        *,
        request: typing.Dict[str, str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        entity_type : str

        entity_id : str

        request : typing.Dict[str, str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.entity_management.set_multiple_entity_ext_info_key_value(
            entity_type="entityType",
            entity_id="entityId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.set_multiple_entity_ext_info_key_value(
            entity_type, entity_id, request=request, request_options=request_options
        )
        return _response.data

    def set_single_entity_ext_info_key_value(
        self,
        entity_type: str,
        entity_id: str,
        *,
        key: typing.Optional[str] = None,
        value: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        entity_type : str

        entity_id : str

        key : typing.Optional[str]

        value : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.entity_management.set_single_entity_ext_info_key_value(
            entity_type="entityType",
            entity_id="entityId",
        )
        """
        _response = self._raw_client.set_single_entity_ext_info_key_value(
            entity_type, entity_id, key=key, value=value, request_options=request_options
        )
        return _response.data

    def remove_entity_ext_info_key_value(
        self,
        entity_type: str,
        entity_id: str,
        *,
        key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        entity_type : str

        entity_id : str

        key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.entity_management.remove_entity_ext_info_key_value(
            entity_type="entityType",
            entity_id="entityId",
        )
        """
        _response = self._raw_client.remove_entity_ext_info_key_value(
            entity_type, entity_id, key=key, request_options=request_options
        )
        return _response.data


class AsyncEntityManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEntityManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEntityManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEntityManagementClient
        """
        return self._raw_client

    async def get_entity_ext_info(
        self, entity_type: str, entity_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        entity_type : str

        entity_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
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
            await client.entity_management.get_entity_ext_info(
                entity_type="entityType",
                entity_id="entityId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_entity_ext_info(entity_type, entity_id, request_options=request_options)
        return _response.data

    async def set_multiple_entity_ext_info_key_value(
        self,
        entity_type: str,
        entity_id: str,
        *,
        request: typing.Dict[str, str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        entity_type : str

        entity_id : str

        request : typing.Dict[str, str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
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
            await client.entity_management.set_multiple_entity_ext_info_key_value(
                entity_type="entityType",
                entity_id="entityId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_multiple_entity_ext_info_key_value(
            entity_type, entity_id, request=request, request_options=request_options
        )
        return _response.data

    async def set_single_entity_ext_info_key_value(
        self,
        entity_type: str,
        entity_id: str,
        *,
        key: typing.Optional[str] = None,
        value: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        entity_type : str

        entity_id : str

        key : typing.Optional[str]

        value : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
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
            await client.entity_management.set_single_entity_ext_info_key_value(
                entity_type="entityType",
                entity_id="entityId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_single_entity_ext_info_key_value(
            entity_type, entity_id, key=key, value=value, request_options=request_options
        )
        return _response.data

    async def remove_entity_ext_info_key_value(
        self,
        entity_type: str,
        entity_id: str,
        *,
        key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        entity_type : str

        entity_id : str

        key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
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
            await client.entity_management.remove_entity_ext_info_key_value(
                entity_type="entityType",
                entity_id="entityId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_entity_ext_info_key_value(
            entity_type, entity_id, key=key, request_options=request_options
        )
        return _response.data
