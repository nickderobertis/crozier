

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.id_attribute import IdAttribute
from ..types.pagination_filter import PaginationFilter
from ..types.partnership_response import PartnershipResponse
from ..types.partnerships_filter import PartnershipsFilter
from ..types.partnerships_response import PartnershipsResponse
from ..types.sorting_timestamps import SortingTimestamps
from .raw_client import AsyncRawPartnershipsClient, RawPartnershipsClient
from .types.partnership_create_request_data import PartnershipCreateRequestData
from .types.partnership_update_request_data import PartnershipUpdateRequestData


OMIT = typing.cast(typing.Any, ...)


class PartnershipsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPartnershipsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPartnershipsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPartnershipsClient
        """
        return self._raw_client

    def get_partnerships(
        self,
        *,
        filter: typing.Optional[PartnershipsFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        sort: typing.Optional[SortingTimestamps] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PartnershipsResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[PartnershipsFilter]

        page : typing.Optional[PaginationFilter]

        sort : typing.Optional[SortingTimestamps]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnershipsResponse
            A list of partnerships

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.partnerships.get_partnerships()
        """
        _response = self._raw_client.get_partnerships(
            filter=filter, page=page, sort=sort, request_options=request_options
        )
        return _response.data

    def create_partnership(
        self, *, data: PartnershipCreateRequestData, request_options: typing.Optional[RequestOptions] = None
    ) -> PartnershipResponse:
        """
        Parameters
        ----------
        data : PartnershipCreateRequestData
            A partnership

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnershipResponse
            The created partnership

        Examples
        --------
        from fern.partnerships import (
            PartnershipCreateRequestData,
            PartnershipCreateRequestDataAttributes,
            PartnershipCreateRequestDataType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.partnerships.create_partnership(
            data=PartnershipCreateRequestData(
                type=PartnershipCreateRequestDataType.PARTNERSHIP,
                attributes=PartnershipCreateRequestDataAttributes(
                    cohort="2022",
                    school_id="24b61d1c-ad95-4000-aee0-afbdd542294a",
                    delivery_partner_id="db2fbf67-b7b7-454f-a1b7-0020411e2314",
                ),
            ),
        )
        """
        _response = self._raw_client.create_partnership(data=data, request_options=request_options)
        return _response.data

    def get_partnership(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PartnershipResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnershipResponse
            A single partnership

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.partnerships.get_partnership(
            id="d0b4a32e-a272-489e-b30a-cb17131457fc",
        )
        """
        _response = self._raw_client.get_partnership(id, request_options=request_options)
        return _response.data

    def update_partnership(
        self,
        id: IdAttribute,
        *,
        data: PartnershipUpdateRequestData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PartnershipResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        data : PartnershipUpdateRequestData
            A partnership update

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnershipResponse
            The updated partnership

        Examples
        --------
        from fern.partnerships import (
            PartnershipUpdateRequestData,
            PartnershipUpdateRequestDataAttributes,
            PartnershipUpdateRequestDataType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.partnerships.update_partnership(
            id="d0b4a32e-a272-489e-b30a-cb17131457fc",
            data=PartnershipUpdateRequestData(
                type=PartnershipUpdateRequestDataType.PARTNERSHIP,
                attributes=PartnershipUpdateRequestDataAttributes(
                    delivery_partner_id="db2fbf67-b7b7-454f-a1b7-0020411e2314",
                ),
            ),
        )
        """
        _response = self._raw_client.update_partnership(id, data=data, request_options=request_options)
        return _response.data


class AsyncPartnershipsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPartnershipsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPartnershipsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPartnershipsClient
        """
        return self._raw_client

    async def get_partnerships(
        self,
        *,
        filter: typing.Optional[PartnershipsFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        sort: typing.Optional[SortingTimestamps] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PartnershipsResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[PartnershipsFilter]

        page : typing.Optional[PaginationFilter]

        sort : typing.Optional[SortingTimestamps]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnershipsResponse
            A list of partnerships

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.partnerships.get_partnerships()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_partnerships(
            filter=filter, page=page, sort=sort, request_options=request_options
        )
        return _response.data

    async def create_partnership(
        self, *, data: PartnershipCreateRequestData, request_options: typing.Optional[RequestOptions] = None
    ) -> PartnershipResponse:
        """
        Parameters
        ----------
        data : PartnershipCreateRequestData
            A partnership

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnershipResponse
            The created partnership

        Examples
        --------
        import asyncio

        from fern.partnerships import (
            PartnershipCreateRequestData,
            PartnershipCreateRequestDataAttributes,
            PartnershipCreateRequestDataType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.partnerships.create_partnership(
                data=PartnershipCreateRequestData(
                    type=PartnershipCreateRequestDataType.PARTNERSHIP,
                    attributes=PartnershipCreateRequestDataAttributes(
                        cohort="2022",
                        school_id="24b61d1c-ad95-4000-aee0-afbdd542294a",
                        delivery_partner_id="db2fbf67-b7b7-454f-a1b7-0020411e2314",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_partnership(data=data, request_options=request_options)
        return _response.data

    async def get_partnership(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PartnershipResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnershipResponse
            A single partnership

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.partnerships.get_partnership(
                id="d0b4a32e-a272-489e-b30a-cb17131457fc",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_partnership(id, request_options=request_options)
        return _response.data

    async def update_partnership(
        self,
        id: IdAttribute,
        *,
        data: PartnershipUpdateRequestData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PartnershipResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        data : PartnershipUpdateRequestData
            A partnership update

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PartnershipResponse
            The updated partnership

        Examples
        --------
        import asyncio

        from fern.partnerships import (
            PartnershipUpdateRequestData,
            PartnershipUpdateRequestDataAttributes,
            PartnershipUpdateRequestDataType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.partnerships.update_partnership(
                id="d0b4a32e-a272-489e-b30a-cb17131457fc",
                data=PartnershipUpdateRequestData(
                    type=PartnershipUpdateRequestDataType.PARTNERSHIP,
                    attributes=PartnershipUpdateRequestDataAttributes(
                        delivery_partner_id="db2fbf67-b7b7-454f-a1b7-0020411e2314",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_partnership(id, data=data, request_options=request_options)
        return _response.data
