

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.id_attribute import IdAttribute
from ..types.pagination_filter import PaginationFilter
from ..types.school_filter import SchoolFilter
from ..types.school_response import SchoolResponse
from ..types.schools_filter import SchoolsFilter
from ..types.schools_response import SchoolsResponse
from ..types.sorting_timestamps import SortingTimestamps
from .raw_client import AsyncRawSchoolsClient, RawSchoolsClient


class SchoolsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSchoolsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSchoolsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSchoolsClient
        """
        return self._raw_client

    def get_schools(
        self,
        *,
        filter: typing.Optional[SchoolsFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        sort: typing.Optional[SortingTimestamps] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SchoolsResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[SchoolsFilter]

        page : typing.Optional[PaginationFilter]

        sort : typing.Optional[SortingTimestamps]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SchoolsResponse
            A list of schools scoped to cohort

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schools.get_schools()
        """
        _response = self._raw_client.get_schools(filter=filter, page=page, sort=sort, request_options=request_options)
        return _response.data

    def get_school(
        self,
        id: IdAttribute,
        *,
        filter: typing.Optional[SchoolFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SchoolResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        filter : typing.Optional[SchoolFilter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SchoolResponse
            A single school scoped to cohort

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schools.get_school(
            id="d0b4a32e-a272-489e-b30a-cb17131457fc",
        )
        """
        _response = self._raw_client.get_school(id, filter=filter, request_options=request_options)
        return _response.data


class AsyncSchoolsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSchoolsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSchoolsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSchoolsClient
        """
        return self._raw_client

    async def get_schools(
        self,
        *,
        filter: typing.Optional[SchoolsFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        sort: typing.Optional[SortingTimestamps] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SchoolsResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[SchoolsFilter]

        page : typing.Optional[PaginationFilter]

        sort : typing.Optional[SortingTimestamps]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SchoolsResponse
            A list of schools scoped to cohort

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schools.get_schools()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_schools(
            filter=filter, page=page, sort=sort, request_options=request_options
        )
        return _response.data

    async def get_school(
        self,
        id: IdAttribute,
        *,
        filter: typing.Optional[SchoolFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SchoolResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        filter : typing.Optional[SchoolFilter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SchoolResponse
            A single school scoped to cohort

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schools.get_school(
                id="d0b4a32e-a272-489e-b30a-cb17131457fc",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_school(id, filter=filter, request_options=request_options)
        return _response.data
