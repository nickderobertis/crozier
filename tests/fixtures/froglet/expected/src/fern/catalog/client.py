

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawCatalogClient, RawCatalogClient
from .types.get_provider_descriptor_response import GetProviderDescriptorResponse
from .types.get_provider_service_response import GetProviderServiceResponse
from .types.list_provider_offers_response_item import ListProviderOffersResponseItem
from .types.list_provider_services_response import ListProviderServicesResponse


class CatalogClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCatalogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCatalogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCatalogClient
        """
        return self._raw_client

    def get_provider_descriptor(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetProviderDescriptorResponse:
        """
        Returns the signed descriptor artifact for this provider. The descriptor contains the provider's identity, transport endpoints, and capability advertisement. Requesters should verify the artifact signature before trusting any of its fields.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProviderDescriptorResponse
            Signed descriptor artifact.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.catalog.get_provider_descriptor()
        """
        _response = self._raw_client.get_provider_descriptor(request_options=request_options)
        return _response.data

    def list_provider_offers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ListProviderOffersResponseItem]:
        """
        Returns all signed offer artifacts currently published by this provider. Only `active` offers are returned by default. Each offer specifies a priced execution profile that requesters can reference in quote requests.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ListProviderOffersResponseItem]
            Array of signed offer artifacts.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.catalog.list_provider_offers()
        """
        _response = self._raw_client.list_provider_offers(request_options=request_options)
        return _response.data

    def list_provider_services(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListProviderServicesResponse:
        """
        Returns a structured catalog of named services hosted by this provider. Services are a higher-level abstraction over offers, including human- readable summaries, input/output schemas, and publication state.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListProviderServicesResponse
            List of services.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.catalog.list_provider_services()
        """
        _response = self._raw_client.list_provider_services(request_options=request_options)
        return _response.data

    def get_provider_service(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetProviderServiceResponse:
        """
        Returns the full record for a specific named service.

        Parameters
        ----------
        service_id : str
            The service identifier (e.g. `service.echo`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProviderServiceResponse
            Single service record.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.catalog.get_provider_service(
            service_id="service_id",
        )
        """
        _response = self._raw_client.get_provider_service(service_id, request_options=request_options)
        return _response.data


class AsyncCatalogClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCatalogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCatalogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCatalogClient
        """
        return self._raw_client

    async def get_provider_descriptor(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetProviderDescriptorResponse:
        """
        Returns the signed descriptor artifact for this provider. The descriptor contains the provider's identity, transport endpoints, and capability advertisement. Requesters should verify the artifact signature before trusting any of its fields.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProviderDescriptorResponse
            Signed descriptor artifact.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.catalog.get_provider_descriptor()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_provider_descriptor(request_options=request_options)
        return _response.data

    async def list_provider_offers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ListProviderOffersResponseItem]:
        """
        Returns all signed offer artifacts currently published by this provider. Only `active` offers are returned by default. Each offer specifies a priced execution profile that requesters can reference in quote requests.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ListProviderOffersResponseItem]
            Array of signed offer artifacts.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.catalog.list_provider_offers()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_provider_offers(request_options=request_options)
        return _response.data

    async def list_provider_services(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListProviderServicesResponse:
        """
        Returns a structured catalog of named services hosted by this provider. Services are a higher-level abstraction over offers, including human- readable summaries, input/output schemas, and publication state.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListProviderServicesResponse
            List of services.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.catalog.list_provider_services()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_provider_services(request_options=request_options)
        return _response.data

    async def get_provider_service(
        self, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetProviderServiceResponse:
        """
        Returns the full record for a specific named service.

        Parameters
        ----------
        service_id : str
            The service identifier (e.g. `service.echo`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProviderServiceResponse
            Single service record.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.catalog.get_provider_service(
                service_id="service_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_provider_service(service_id, request_options=request_options)
        return _response.data
