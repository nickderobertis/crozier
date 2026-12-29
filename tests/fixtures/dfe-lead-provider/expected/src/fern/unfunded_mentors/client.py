

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.id_attribute import IdAttribute
from ..types.pagination_filter import PaginationFilter
from ..types.sorting_timestamps import SortingTimestamps
from ..types.unfunded_mentor_response import UnfundedMentorResponse
from ..types.unfunded_mentors_filter import UnfundedMentorsFilter
from ..types.unfunded_mentors_response import UnfundedMentorsResponse
from .raw_client import AsyncRawUnfundedMentorsClient, RawUnfundedMentorsClient


class UnfundedMentorsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUnfundedMentorsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUnfundedMentorsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUnfundedMentorsClient
        """
        return self._raw_client

    def get_unfunded_mentors(
        self,
        *,
        filter: typing.Optional[UnfundedMentorsFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        sort: typing.Optional[SortingTimestamps] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UnfundedMentorsResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[UnfundedMentorsFilter]

        page : typing.Optional[PaginationFilter]

        sort : typing.Optional[SortingTimestamps]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnfundedMentorsResponse
            A list of unfunded mentors

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.unfunded_mentors.get_unfunded_mentors()
        """
        _response = self._raw_client.get_unfunded_mentors(
            filter=filter, page=page, sort=sort, request_options=request_options
        )
        return _response.data

    def get_unfunded_mentor(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UnfundedMentorResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnfundedMentorResponse
            A single unfunded mentor

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.unfunded_mentors.get_unfunded_mentor(
            id="d0b4a32e-a272-489e-b30a-cb17131457fc",
        )
        """
        _response = self._raw_client.get_unfunded_mentor(id, request_options=request_options)
        return _response.data


class AsyncUnfundedMentorsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUnfundedMentorsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUnfundedMentorsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUnfundedMentorsClient
        """
        return self._raw_client

    async def get_unfunded_mentors(
        self,
        *,
        filter: typing.Optional[UnfundedMentorsFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        sort: typing.Optional[SortingTimestamps] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UnfundedMentorsResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[UnfundedMentorsFilter]

        page : typing.Optional[PaginationFilter]

        sort : typing.Optional[SortingTimestamps]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnfundedMentorsResponse
            A list of unfunded mentors

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.unfunded_mentors.get_unfunded_mentors()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_unfunded_mentors(
            filter=filter, page=page, sort=sort, request_options=request_options
        )
        return _response.data

    async def get_unfunded_mentor(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UnfundedMentorResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnfundedMentorResponse
            A single unfunded mentor

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.unfunded_mentors.get_unfunded_mentor(
                id="d0b4a32e-a272-489e-b30a-cb17131457fc",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_unfunded_mentor(id, request_options=request_options)
        return _response.data
