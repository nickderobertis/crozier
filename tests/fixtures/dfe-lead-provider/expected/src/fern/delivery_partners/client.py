

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.delivery_partner_response import DeliveryPartnerResponse
from ..types.delivery_partners_filter import DeliveryPartnersFilter
from ..types.delivery_partners_response import DeliveryPartnersResponse
from ..types.id_attribute import IdAttribute
from ..types.pagination_filter import PaginationFilter
from ..types.sorting_timestamps import SortingTimestamps
from .raw_client import AsyncRawDeliveryPartnersClient, RawDeliveryPartnersClient


class DeliveryPartnersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDeliveryPartnersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDeliveryPartnersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDeliveryPartnersClient
        """
        return self._raw_client

    def get_delivery_partners(
        self,
        *,
        filter: typing.Optional[DeliveryPartnersFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        sort: typing.Optional[SortingTimestamps] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeliveryPartnersResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[DeliveryPartnersFilter]

        page : typing.Optional[PaginationFilter]

        sort : typing.Optional[SortingTimestamps]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeliveryPartnersResponse
            A list of delivery partners

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.delivery_partners.get_delivery_partners()
        """
        _response = self._raw_client.get_delivery_partners(
            filter=filter, page=page, sort=sort, request_options=request_options
        )
        return _response.data

    def get_delivery_partner(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeliveryPartnerResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeliveryPartnerResponse
            A single delivery partner

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.delivery_partners.get_delivery_partner(
            id="d0b4a32e-a272-489e-b30a-cb17131457fc",
        )
        """
        _response = self._raw_client.get_delivery_partner(id, request_options=request_options)
        return _response.data


class AsyncDeliveryPartnersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDeliveryPartnersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDeliveryPartnersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDeliveryPartnersClient
        """
        return self._raw_client

    async def get_delivery_partners(
        self,
        *,
        filter: typing.Optional[DeliveryPartnersFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        sort: typing.Optional[SortingTimestamps] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeliveryPartnersResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[DeliveryPartnersFilter]

        page : typing.Optional[PaginationFilter]

        sort : typing.Optional[SortingTimestamps]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeliveryPartnersResponse
            A list of delivery partners

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.delivery_partners.get_delivery_partners()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_delivery_partners(
            filter=filter, page=page, sort=sort, request_options=request_options
        )
        return _response.data

    async def get_delivery_partner(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeliveryPartnerResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeliveryPartnerResponse
            A single delivery partner

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.delivery_partners.get_delivery_partner(
                id="d0b4a32e-a272-489e-b30a-cb17131457fc",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_delivery_partner(id, request_options=request_options)
        return _response.data
