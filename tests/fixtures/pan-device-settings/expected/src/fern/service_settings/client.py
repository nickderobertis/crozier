

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.service_settings import ServiceSettings
from .raw_client import AsyncRawServiceSettingsClient, RawServiceSettingsClient


OMIT = typing.cast(typing.Any, ...)


class ServiceSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawServiceSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawServiceSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawServiceSettingsClient
        """
        return self._raw_client

    def list_service_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ServiceSettings]:
        """
        Retrieve a list of service settings.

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
        typing.List[ServiceSettings]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.service_settings.list_service_settings()
        """
        _response = self._raw_client.list_service_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    def create_service_settings(
        self, *, request: ServiceSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceSettings:
        """
        Create new service settings.

        Parameters
        ----------
        request : ServiceSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceSettings
            Created

        Examples
        --------
        from fern import FernApi, ServiceSettingsFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.service_settings.create_service_settings(
            request=ServiceSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_service_settings(request=request, request_options=request_options)
        return _response.data

    def get_service_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceSettings:
        """
        Retrieve existing service settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceSettings
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.service_settings.get_service_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.get_service_settings_by_id(id, request_options=request_options)
        return _response.data

    def update_service_settings_by_id(
        self, id: str, *, request: ServiceSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceSettings:
        """
        Update the service settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : ServiceSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceSettings
            OK

        Examples
        --------
        from fern import FernApi, ServiceSettingsFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.service_settings.update_service_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
            request=ServiceSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_service_settings_by_id(id, request=request, request_options=request_options)
        return _response.data

    def delete_service_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the service settings.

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
        client.service_settings.delete_service_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.delete_service_settings_by_id(id, request_options=request_options)
        return _response.data


class AsyncServiceSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawServiceSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawServiceSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawServiceSettingsClient
        """
        return self._raw_client

    async def list_service_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ServiceSettings]:
        """
        Retrieve a list of service settings.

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
        typing.List[ServiceSettings]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_settings.list_service_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_service_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    async def create_service_settings(
        self, *, request: ServiceSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceSettings:
        """
        Create new service settings.

        Parameters
        ----------
        request : ServiceSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceSettings
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ServiceSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_settings.create_service_settings(
                request=ServiceSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_service_settings(request=request, request_options=request_options)
        return _response.data

    async def get_service_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceSettings:
        """
        Retrieve existing service settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_settings.get_service_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_service_settings_by_id(id, request_options=request_options)
        return _response.data

    async def update_service_settings_by_id(
        self, id: str, *, request: ServiceSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceSettings:
        """
        Update the service settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : ServiceSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ServiceSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_settings.update_service_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
                request=ServiceSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_service_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_service_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the service settings.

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
            await client.service_settings.delete_service_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_service_settings_by_id(id, request_options=request_options)
        return _response.data
