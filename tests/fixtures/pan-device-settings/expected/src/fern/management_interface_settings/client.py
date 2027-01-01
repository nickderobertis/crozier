

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.management_interface import ManagementInterface
from .raw_client import AsyncRawManagementInterfaceSettingsClient, RawManagementInterfaceSettingsClient


OMIT = typing.cast(typing.Any, ...)


class ManagementInterfaceSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManagementInterfaceSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManagementInterfaceSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManagementInterfaceSettingsClient
        """
        return self._raw_client

    def list_management_interface_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ManagementInterface]:
        """
        Retrieve a list of management interface settings.

        Parameters
        ----------
        folder : typing.Optional[str]
            The folder in which the resource is defined

        snippet : typing.Optional[str]
            The snippet in which the resource is defined

        device : typing.Optional[str]
            The device in which the resource is defined

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ManagementInterface]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.management_interface_settings.list_management_interface_settings()
        """
        _response = self._raw_client.list_management_interface_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    def create_management_interface_settings(
        self, *, request: ManagementInterface, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagementInterface:
        """
        Create new management interface settings.

        Parameters
        ----------
        request : ManagementInterface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagementInterface
            Created

        Examples
        --------
        from fern import FernApi, ManagementInterfaceFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.management_interface_settings.create_management_interface_settings(
            request=ManagementInterfaceFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_management_interface_settings(
            request=request, request_options=request_options
        )
        return _response.data

    def get_management_interface_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagementInterface:
        """
        Retrieve existing management interface settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagementInterface
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.management_interface_settings.get_management_interface_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.get_management_interface_settings_by_id(id, request_options=request_options)
        return _response.data

    def update_management_interface_settings_by_id(
        self, id: str, *, request: ManagementInterface, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagementInterface:
        """
        Update the management interface settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : ManagementInterface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagementInterface
            OK

        Examples
        --------
        from fern import FernApi, ManagementInterfaceFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.management_interface_settings.update_management_interface_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
            request=ManagementInterfaceFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_management_interface_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    def delete_management_interface_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the management interface settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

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
        client.management_interface_settings.delete_management_interface_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.delete_management_interface_settings_by_id(id, request_options=request_options)
        return _response.data


class AsyncManagementInterfaceSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManagementInterfaceSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManagementInterfaceSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManagementInterfaceSettingsClient
        """
        return self._raw_client

    async def list_management_interface_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ManagementInterface]:
        """
        Retrieve a list of management interface settings.

        Parameters
        ----------
        folder : typing.Optional[str]
            The folder in which the resource is defined

        snippet : typing.Optional[str]
            The snippet in which the resource is defined

        device : typing.Optional[str]
            The device in which the resource is defined

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ManagementInterface]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.management_interface_settings.list_management_interface_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_management_interface_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    async def create_management_interface_settings(
        self, *, request: ManagementInterface, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagementInterface:
        """
        Create new management interface settings.

        Parameters
        ----------
        request : ManagementInterface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagementInterface
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ManagementInterfaceFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.management_interface_settings.create_management_interface_settings(
                request=ManagementInterfaceFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_management_interface_settings(
            request=request, request_options=request_options
        )
        return _response.data

    async def get_management_interface_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagementInterface:
        """
        Retrieve existing management interface settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagementInterface
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.management_interface_settings.get_management_interface_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_management_interface_settings_by_id(id, request_options=request_options)
        return _response.data

    async def update_management_interface_settings_by_id(
        self, id: str, *, request: ManagementInterface, request_options: typing.Optional[RequestOptions] = None
    ) -> ManagementInterface:
        """
        Update the management interface settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : ManagementInterface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagementInterface
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ManagementInterfaceFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.management_interface_settings.update_management_interface_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
                request=ManagementInterfaceFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_management_interface_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_management_interface_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the management interface settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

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
            await client.management_interface_settings.delete_management_interface_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_management_interface_settings_by_id(
            id, request_options=request_options
        )
        return _response.data
