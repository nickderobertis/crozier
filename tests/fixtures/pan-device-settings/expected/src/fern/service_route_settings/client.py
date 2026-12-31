

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.service_route import ServiceRoute
from .raw_client import AsyncRawServiceRouteSettingsClient, RawServiceRouteSettingsClient


OMIT = typing.cast(typing.Any, ...)


class ServiceRouteSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawServiceRouteSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawServiceRouteSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawServiceRouteSettingsClient
        """
        return self._raw_client

    def list_service_route_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ServiceRoute]:
        """
        Retrieve a list of service route settings.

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
        typing.List[ServiceRoute]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.service_route_settings.list_service_route_settings()
        """
        _response = self._raw_client.list_service_route_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    def create_service_route_settings(
        self, *, request: ServiceRoute, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceRoute:
        """
        Create new service route settings.

        Parameters
        ----------
        request : ServiceRoute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceRoute
            Created

        Examples
        --------
        from fern import FernApi, ServiceRouteFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.service_route_settings.create_service_route_settings(
            request=ServiceRouteFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_service_route_settings(request=request, request_options=request_options)
        return _response.data

    def get_service_route_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceRoute:
        """
        Retrieve existing service route settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceRoute
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.service_route_settings.get_service_route_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.get_service_route_settings_by_id(id, request_options=request_options)
        return _response.data

    def update_service_route_settings_by_id(
        self, id: str, *, request: ServiceRoute, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceRoute:
        """
        Update the service route settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : ServiceRoute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceRoute
            OK

        Examples
        --------
        from fern import FernApi, ServiceRouteFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.service_route_settings.update_service_route_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
            request=ServiceRouteFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_service_route_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    def delete_service_route_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the service route settings.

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
        client.service_route_settings.delete_service_route_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.delete_service_route_settings_by_id(id, request_options=request_options)
        return _response.data


class AsyncServiceRouteSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawServiceRouteSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawServiceRouteSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawServiceRouteSettingsClient
        """
        return self._raw_client

    async def list_service_route_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ServiceRoute]:
        """
        Retrieve a list of service route settings.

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
        typing.List[ServiceRoute]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_route_settings.list_service_route_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_service_route_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    async def create_service_route_settings(
        self, *, request: ServiceRoute, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceRoute:
        """
        Create new service route settings.

        Parameters
        ----------
        request : ServiceRoute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceRoute
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ServiceRouteFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_route_settings.create_service_route_settings(
                request=ServiceRouteFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_service_route_settings(
            request=request, request_options=request_options
        )
        return _response.data

    async def get_service_route_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceRoute:
        """
        Retrieve existing service route settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceRoute
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_route_settings.get_service_route_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_service_route_settings_by_id(id, request_options=request_options)
        return _response.data

    async def update_service_route_settings_by_id(
        self, id: str, *, request: ServiceRoute, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceRoute:
        """
        Update the service route settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : ServiceRoute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceRoute
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ServiceRouteFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.service_route_settings.update_service_route_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
                request=ServiceRouteFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_service_route_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_service_route_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the service route settings.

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
            await client.service_route_settings.delete_service_route_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_service_route_settings_by_id(id, request_options=request_options)
        return _response.data
