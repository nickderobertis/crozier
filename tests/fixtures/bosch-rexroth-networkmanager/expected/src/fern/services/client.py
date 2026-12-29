

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.one_of_service import OneOfService
from ..types.one_of_service_configuration import OneOfServiceConfiguration
from ..types.service_name import ServiceName
from ..types.services import Services
from .raw_client import AsyncRawServicesClient, RawServicesClient
from .types.get_service_configuration_request_service_name import GetServiceConfigurationRequestServiceName
from .types.get_service_request_service_name import GetServiceRequestServiceName
from .types.set_service_configuration_request_service_name import SetServiceConfigurationRequestServiceName
from .types.set_service_request_service_name import SetServiceRequestServiceName


OMIT = typing.cast(typing.Any, ...)


class ServicesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawServicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawServicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawServicesClient
        """
        return self._raw_client

    def get_services(self, *, request_options: typing.Optional[RequestOptions] = None) -> Services:
        """
        Receives the current state of the network discovery services

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Services
            OK.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.get_services()
        """
        _response = self._raw_client.get_services(request_options=request_options)
        return _response.data

    def get_service(
        self, service_name: GetServiceRequestServiceName, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OneOfService:
        """
        Receives the current state of the network discovery services

        Parameters
        ----------
        service_name : GetServiceRequestServiceName
            Name of service

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OneOfService
            OK.

        Examples
        --------
        from fern.services import GetServiceRequestServiceName

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.get_service(
            service_name=GetServiceRequestServiceName.GRATUITOUS_ARP,
        )
        """
        _response = self._raw_client.get_service(service_name, request_options=request_options)
        return _response.data

    def set_service(
        self,
        service_name: SetServiceRequestServiceName,
        *,
        name: typing.Optional[ServiceName] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Activate and deactivate service

        Parameters
        ----------
        service_name : SetServiceRequestServiceName
            Name of service

        name : typing.Optional[ServiceName]
            The name of the service

        enabled : typing.Optional[bool]
            Service is enabled

        active : typing.Optional[bool]
            Service is active

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.services import SetServiceRequestServiceName

        from fern import FernApi, ServiceName

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.set_service(
            service_name=SetServiceRequestServiceName.GRATUITOUS_ARP,
            name=ServiceName.GRATUITOUS_ARP,
            enabled=True,
        )
        """
        _response = self._raw_client.set_service(
            service_name, name=name, enabled=enabled, active=active, request_options=request_options
        )
        return _response.data

    def get_service_configuration(
        self,
        service_name: GetServiceConfigurationRequestServiceName,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OneOfServiceConfiguration:
        """
        Get the configuration of a network discovery service

        Parameters
        ----------
        service_name : GetServiceConfigurationRequestServiceName
            Name of service to configure

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OneOfServiceConfiguration
            OK.

        Examples
        --------
        from fern.services import GetServiceConfigurationRequestServiceName

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.get_service_configuration(
            service_name=GetServiceConfigurationRequestServiceName.GRATUITOUS_ARP,
        )
        """
        _response = self._raw_client.get_service_configuration(service_name, request_options=request_options)
        return _response.data

    def set_service_configuration(
        self,
        service_name: SetServiceConfigurationRequestServiceName,
        *,
        interval: typing.Optional[int] = OMIT,
        on_startup: typing.Optional[bool] = OMIT,
        count: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Configure the selected service

        Parameters
        ----------
        service_name : SetServiceConfigurationRequestServiceName
            Name of service to configure

        interval : typing.Optional[int]
            Gratuitous arp message interval in seconds

        on_startup : typing.Optional[bool]
            Send gratuitous arp messages on startup

        count : typing.Optional[int]
            Number of gratuitous arp messages, only positive values are valid, otherwide default is used

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.services import SetServiceConfigurationRequestServiceName

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.set_service_configuration(
            service_name=SetServiceConfigurationRequestServiceName.GRATUITOUS_ARP,
        )
        """
        _response = self._raw_client.set_service_configuration(
            service_name, interval=interval, on_startup=on_startup, count=count, request_options=request_options
        )
        return _response.data


class AsyncServicesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawServicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawServicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawServicesClient
        """
        return self._raw_client

    async def get_services(self, *, request_options: typing.Optional[RequestOptions] = None) -> Services:
        """
        Receives the current state of the network discovery services

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Services
            OK.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.get_services()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_services(request_options=request_options)
        return _response.data

    async def get_service(
        self, service_name: GetServiceRequestServiceName, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OneOfService:
        """
        Receives the current state of the network discovery services

        Parameters
        ----------
        service_name : GetServiceRequestServiceName
            Name of service

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OneOfService
            OK.

        Examples
        --------
        import asyncio

        from fern.services import GetServiceRequestServiceName

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.get_service(
                service_name=GetServiceRequestServiceName.GRATUITOUS_ARP,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_service(service_name, request_options=request_options)
        return _response.data

    async def set_service(
        self,
        service_name: SetServiceRequestServiceName,
        *,
        name: typing.Optional[ServiceName] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Activate and deactivate service

        Parameters
        ----------
        service_name : SetServiceRequestServiceName
            Name of service

        name : typing.Optional[ServiceName]
            The name of the service

        enabled : typing.Optional[bool]
            Service is enabled

        active : typing.Optional[bool]
            Service is active

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.services import SetServiceRequestServiceName

        from fern import AsyncFernApi, ServiceName

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.set_service(
                service_name=SetServiceRequestServiceName.GRATUITOUS_ARP,
                name=ServiceName.GRATUITOUS_ARP,
                enabled=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_service(
            service_name, name=name, enabled=enabled, active=active, request_options=request_options
        )
        return _response.data

    async def get_service_configuration(
        self,
        service_name: GetServiceConfigurationRequestServiceName,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OneOfServiceConfiguration:
        """
        Get the configuration of a network discovery service

        Parameters
        ----------
        service_name : GetServiceConfigurationRequestServiceName
            Name of service to configure

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OneOfServiceConfiguration
            OK.

        Examples
        --------
        import asyncio

        from fern.services import GetServiceConfigurationRequestServiceName

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.get_service_configuration(
                service_name=GetServiceConfigurationRequestServiceName.GRATUITOUS_ARP,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_service_configuration(service_name, request_options=request_options)
        return _response.data

    async def set_service_configuration(
        self,
        service_name: SetServiceConfigurationRequestServiceName,
        *,
        interval: typing.Optional[int] = OMIT,
        on_startup: typing.Optional[bool] = OMIT,
        count: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Configure the selected service

        Parameters
        ----------
        service_name : SetServiceConfigurationRequestServiceName
            Name of service to configure

        interval : typing.Optional[int]
            Gratuitous arp message interval in seconds

        on_startup : typing.Optional[bool]
            Send gratuitous arp messages on startup

        count : typing.Optional[int]
            Number of gratuitous arp messages, only positive values are valid, otherwide default is used

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.services import SetServiceConfigurationRequestServiceName

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.set_service_configuration(
                service_name=SetServiceConfigurationRequestServiceName.GRATUITOUS_ARP,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_service_configuration(
            service_name, interval=interval, on_startup=on_startup, count=count, request_options=request_options
        )
        return _response.data
