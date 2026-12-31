

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.roadmap_feature_response import RoadmapFeatureResponse
from ..types.roadmap_list_response import RoadmapListResponse
from ..types.roadmap_stats_response import RoadmapStatsResponse
from .raw_client import AsyncRawRoadmapClient, RawRoadmapClient
from .types.get_roadmap_request_sort import GetRoadmapRequestSort
from .types.get_roadmap_request_status import GetRoadmapRequestStatus


class RoadmapClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRoadmapClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRoadmapClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRoadmapClient
        """
        return self._raw_client

    def get_roadmap(
        self,
        *,
        status: typing.Optional[GetRoadmapRequestStatus] = None,
        sort: typing.Optional[GetRoadmapRequestSort] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        exclude_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoadmapListResponse:
        """
        Fetch roadmap features with optional filtering, sorting, and pagination.

        This endpoint has no user session of its own: call it with an API key holding the
        `roadmap:read` scope, or from a whitelisted first-party origin. A request with neither is
        rejected with `401`.

        Parameters
        ----------
        status : typing.Optional[GetRoadmapRequestStatus]
            Filter features by status

        sort : typing.Optional[GetRoadmapRequestSort]
            Sort order. `recently-completed` orders by completion date (nulls last), then by last
            update.

        limit : typing.Optional[int]
            Items per page. Values above 50 are rejected with `400`.

        offset : typing.Optional[int]
            Number of items to skip. Mutually redundant with `page` — `page` wins if both are sent.

        page : typing.Optional[int]
            1-based page index. An alternative to `offset`.

        page_size : typing.Optional[int]
            Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.

        exclude_id : typing.Optional[str]
            Omit one feature from the results — useful for "related features" lists.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoadmapListResponse
            Roadmap features fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.roadmap.get_roadmap()
        """
        _response = self._raw_client.get_roadmap(
            status=status,
            sort=sort,
            limit=limit,
            offset=offset,
            page=page,
            page_size=page_size,
            exclude_id=exclude_id,
            request_options=request_options,
        )
        return _response.data

    def get_roadmap_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> RoadmapStatsResponse:
        """
        Retrieve aggregated roadmap statistics.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoadmapStatsResponse
            Roadmap stats fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.roadmap.get_roadmap_stats()
        """
        _response = self._raw_client.get_roadmap_stats(request_options=request_options)
        return _response.data

    def get_roadmap_feature_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RoadmapFeatureResponse:
        """
        Fetch detailed roadmap feature by ID.

        Parameters
        ----------
        id : str
            Feature ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoadmapFeatureResponse
            Feature fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.roadmap.get_roadmap_feature_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_roadmap_feature_by_id(id, request_options=request_options)
        return _response.data


class AsyncRoadmapClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRoadmapClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRoadmapClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRoadmapClient
        """
        return self._raw_client

    async def get_roadmap(
        self,
        *,
        status: typing.Optional[GetRoadmapRequestStatus] = None,
        sort: typing.Optional[GetRoadmapRequestSort] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        exclude_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RoadmapListResponse:
        """
        Fetch roadmap features with optional filtering, sorting, and pagination.

        This endpoint has no user session of its own: call it with an API key holding the
        `roadmap:read` scope, or from a whitelisted first-party origin. A request with neither is
        rejected with `401`.

        Parameters
        ----------
        status : typing.Optional[GetRoadmapRequestStatus]
            Filter features by status

        sort : typing.Optional[GetRoadmapRequestSort]
            Sort order. `recently-completed` orders by completion date (nulls last), then by last
            update.

        limit : typing.Optional[int]
            Items per page. Values above 50 are rejected with `400`.

        offset : typing.Optional[int]
            Number of items to skip. Mutually redundant with `page` — `page` wins if both are sent.

        page : typing.Optional[int]
            1-based page index. An alternative to `offset`.

        page_size : typing.Optional[int]
            Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.

        exclude_id : typing.Optional[str]
            Omit one feature from the results — useful for "related features" lists.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoadmapListResponse
            Roadmap features fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.roadmap.get_roadmap()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_roadmap(
            status=status,
            sort=sort,
            limit=limit,
            offset=offset,
            page=page,
            page_size=page_size,
            exclude_id=exclude_id,
            request_options=request_options,
        )
        return _response.data

    async def get_roadmap_stats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RoadmapStatsResponse:
        """
        Retrieve aggregated roadmap statistics.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoadmapStatsResponse
            Roadmap stats fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.roadmap.get_roadmap_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_roadmap_stats(request_options=request_options)
        return _response.data

    async def get_roadmap_feature_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RoadmapFeatureResponse:
        """
        Fetch detailed roadmap feature by ID.

        Parameters
        ----------
        id : str
            Feature ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RoadmapFeatureResponse
            Feature fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.roadmap.get_roadmap_feature_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_roadmap_feature_by_id(id, request_options=request_options)
        return _response.data
