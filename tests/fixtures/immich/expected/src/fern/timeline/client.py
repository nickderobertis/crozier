

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.asset_order import AssetOrder
from ..types.asset_order_by import AssetOrderBy
from ..types.asset_visibility import AssetVisibility
from ..types.time_bucket_asset_response_dto import TimeBucketAssetResponseDto
from ..types.time_buckets_response_dto import TimeBucketsResponseDto
from .raw_client import AsyncRawTimelineClient, RawTimelineClient


class TimelineClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTimelineClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTimelineClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTimelineClient
        """
        return self._raw_client

    def get_time_bucket(
        self,
        *,
        time_bucket: str,
        album_id: typing.Optional[str] = None,
        bbox: typing.Optional[str] = None,
        is_favorite: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        key: typing.Optional[str] = None,
        order: typing.Optional[AssetOrder] = None,
        order_by: typing.Optional[AssetOrderBy] = None,
        person_id: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        visibility: typing.Optional[AssetVisibility] = None,
        with_coordinates: typing.Optional[bool] = None,
        with_partners: typing.Optional[bool] = None,
        with_stacked: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TimeBucketAssetResponseDto:
        """
        Retrieve a string of all asset ids in a given time bucket.

        Parameters
        ----------
        time_bucket : str
            Time bucket identifier in YYYY-MM-DDT00:00:00.000Z format

        album_id : typing.Optional[str]
            Filter assets belonging to a specific album

        bbox : typing.Optional[str]
            Bounding box coordinates as west,south,east,north (WGS84)

        is_favorite : typing.Optional[bool]
            Filter by favorite status (true for favorites only, false for non-favorites only)

        is_trashed : typing.Optional[bool]
            Filter by trash status (true for trashed assets only, false for non-trashed only)

        key : typing.Optional[str]

        order : typing.Optional[AssetOrder]
            Sort order for assets within time buckets (ASC for oldest first, DESC for newest first)

        order_by : typing.Optional[AssetOrderBy]
            Date to group and order assets by (takenAt for date taken, createdAt for date added to Immich)

        person_id : typing.Optional[str]
            Filter assets containing a specific person (face recognition)

        slug : typing.Optional[str]

        tag_id : typing.Optional[str]
            Filter assets with a specific tag

        user_id : typing.Optional[str]
            Filter assets by specific user ID

        visibility : typing.Optional[AssetVisibility]
            Filter by asset visibility status (ARCHIVE, TIMELINE, HIDDEN, LOCKED)

        with_coordinates : typing.Optional[bool]
            Include location data in the response

        with_partners : typing.Optional[bool]
            Include assets shared by partners

        with_stacked : typing.Optional[bool]
            Include stacked assets in the response. When true, only primary assets from stacks are returned.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimeBucketAssetResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.timeline.get_time_bucket(
            bbox="11.075683,49.416711,11.117589,49.454875",
            time_bucket="2024-01-01T00:00:00.000Z",
        )
        """
        _response = self._raw_client.get_time_bucket(
            time_bucket=time_bucket,
            album_id=album_id,
            bbox=bbox,
            is_favorite=is_favorite,
            is_trashed=is_trashed,
            key=key,
            order=order,
            order_by=order_by,
            person_id=person_id,
            slug=slug,
            tag_id=tag_id,
            user_id=user_id,
            visibility=visibility,
            with_coordinates=with_coordinates,
            with_partners=with_partners,
            with_stacked=with_stacked,
            request_options=request_options,
        )
        return _response.data

    def get_time_buckets(
        self,
        *,
        album_id: typing.Optional[str] = None,
        bbox: typing.Optional[str] = None,
        is_favorite: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        key: typing.Optional[str] = None,
        order: typing.Optional[AssetOrder] = None,
        order_by: typing.Optional[AssetOrderBy] = None,
        person_id: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        visibility: typing.Optional[AssetVisibility] = None,
        with_coordinates: typing.Optional[bool] = None,
        with_partners: typing.Optional[bool] = None,
        with_stacked: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[TimeBucketsResponseDto]:
        """
        Retrieve a list of all minimal time buckets.

        Parameters
        ----------
        album_id : typing.Optional[str]
            Filter assets belonging to a specific album

        bbox : typing.Optional[str]
            Bounding box coordinates as west,south,east,north (WGS84)

        is_favorite : typing.Optional[bool]
            Filter by favorite status (true for favorites only, false for non-favorites only)

        is_trashed : typing.Optional[bool]
            Filter by trash status (true for trashed assets only, false for non-trashed only)

        key : typing.Optional[str]

        order : typing.Optional[AssetOrder]
            Sort order for assets within time buckets (ASC for oldest first, DESC for newest first)

        order_by : typing.Optional[AssetOrderBy]
            Date to group and order assets by (takenAt for date taken, createdAt for date added to Immich)

        person_id : typing.Optional[str]
            Filter assets containing a specific person (face recognition)

        slug : typing.Optional[str]

        tag_id : typing.Optional[str]
            Filter assets with a specific tag

        user_id : typing.Optional[str]
            Filter assets by specific user ID

        visibility : typing.Optional[AssetVisibility]
            Filter by asset visibility status (ARCHIVE, TIMELINE, HIDDEN, LOCKED)

        with_coordinates : typing.Optional[bool]
            Include location data in the response

        with_partners : typing.Optional[bool]
            Include assets shared by partners

        with_stacked : typing.Optional[bool]
            Include stacked assets in the response. When true, only primary assets from stacks are returned.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TimeBucketsResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.timeline.get_time_buckets(
            bbox="11.075683,49.416711,11.117589,49.454875",
        )
        """
        _response = self._raw_client.get_time_buckets(
            album_id=album_id,
            bbox=bbox,
            is_favorite=is_favorite,
            is_trashed=is_trashed,
            key=key,
            order=order,
            order_by=order_by,
            person_id=person_id,
            slug=slug,
            tag_id=tag_id,
            user_id=user_id,
            visibility=visibility,
            with_coordinates=with_coordinates,
            with_partners=with_partners,
            with_stacked=with_stacked,
            request_options=request_options,
        )
        return _response.data


class AsyncTimelineClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTimelineClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTimelineClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTimelineClient
        """
        return self._raw_client

    async def get_time_bucket(
        self,
        *,
        time_bucket: str,
        album_id: typing.Optional[str] = None,
        bbox: typing.Optional[str] = None,
        is_favorite: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        key: typing.Optional[str] = None,
        order: typing.Optional[AssetOrder] = None,
        order_by: typing.Optional[AssetOrderBy] = None,
        person_id: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        visibility: typing.Optional[AssetVisibility] = None,
        with_coordinates: typing.Optional[bool] = None,
        with_partners: typing.Optional[bool] = None,
        with_stacked: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TimeBucketAssetResponseDto:
        """
        Retrieve a string of all asset ids in a given time bucket.

        Parameters
        ----------
        time_bucket : str
            Time bucket identifier in YYYY-MM-DDT00:00:00.000Z format

        album_id : typing.Optional[str]
            Filter assets belonging to a specific album

        bbox : typing.Optional[str]
            Bounding box coordinates as west,south,east,north (WGS84)

        is_favorite : typing.Optional[bool]
            Filter by favorite status (true for favorites only, false for non-favorites only)

        is_trashed : typing.Optional[bool]
            Filter by trash status (true for trashed assets only, false for non-trashed only)

        key : typing.Optional[str]

        order : typing.Optional[AssetOrder]
            Sort order for assets within time buckets (ASC for oldest first, DESC for newest first)

        order_by : typing.Optional[AssetOrderBy]
            Date to group and order assets by (takenAt for date taken, createdAt for date added to Immich)

        person_id : typing.Optional[str]
            Filter assets containing a specific person (face recognition)

        slug : typing.Optional[str]

        tag_id : typing.Optional[str]
            Filter assets with a specific tag

        user_id : typing.Optional[str]
            Filter assets by specific user ID

        visibility : typing.Optional[AssetVisibility]
            Filter by asset visibility status (ARCHIVE, TIMELINE, HIDDEN, LOCKED)

        with_coordinates : typing.Optional[bool]
            Include location data in the response

        with_partners : typing.Optional[bool]
            Include assets shared by partners

        with_stacked : typing.Optional[bool]
            Include stacked assets in the response. When true, only primary assets from stacks are returned.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimeBucketAssetResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timeline.get_time_bucket(
                bbox="11.075683,49.416711,11.117589,49.454875",
                time_bucket="2024-01-01T00:00:00.000Z",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_time_bucket(
            time_bucket=time_bucket,
            album_id=album_id,
            bbox=bbox,
            is_favorite=is_favorite,
            is_trashed=is_trashed,
            key=key,
            order=order,
            order_by=order_by,
            person_id=person_id,
            slug=slug,
            tag_id=tag_id,
            user_id=user_id,
            visibility=visibility,
            with_coordinates=with_coordinates,
            with_partners=with_partners,
            with_stacked=with_stacked,
            request_options=request_options,
        )
        return _response.data

    async def get_time_buckets(
        self,
        *,
        album_id: typing.Optional[str] = None,
        bbox: typing.Optional[str] = None,
        is_favorite: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        key: typing.Optional[str] = None,
        order: typing.Optional[AssetOrder] = None,
        order_by: typing.Optional[AssetOrderBy] = None,
        person_id: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        visibility: typing.Optional[AssetVisibility] = None,
        with_coordinates: typing.Optional[bool] = None,
        with_partners: typing.Optional[bool] = None,
        with_stacked: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[TimeBucketsResponseDto]:
        """
        Retrieve a list of all minimal time buckets.

        Parameters
        ----------
        album_id : typing.Optional[str]
            Filter assets belonging to a specific album

        bbox : typing.Optional[str]
            Bounding box coordinates as west,south,east,north (WGS84)

        is_favorite : typing.Optional[bool]
            Filter by favorite status (true for favorites only, false for non-favorites only)

        is_trashed : typing.Optional[bool]
            Filter by trash status (true for trashed assets only, false for non-trashed only)

        key : typing.Optional[str]

        order : typing.Optional[AssetOrder]
            Sort order for assets within time buckets (ASC for oldest first, DESC for newest first)

        order_by : typing.Optional[AssetOrderBy]
            Date to group and order assets by (takenAt for date taken, createdAt for date added to Immich)

        person_id : typing.Optional[str]
            Filter assets containing a specific person (face recognition)

        slug : typing.Optional[str]

        tag_id : typing.Optional[str]
            Filter assets with a specific tag

        user_id : typing.Optional[str]
            Filter assets by specific user ID

        visibility : typing.Optional[AssetVisibility]
            Filter by asset visibility status (ARCHIVE, TIMELINE, HIDDEN, LOCKED)

        with_coordinates : typing.Optional[bool]
            Include location data in the response

        with_partners : typing.Optional[bool]
            Include assets shared by partners

        with_stacked : typing.Optional[bool]
            Include stacked assets in the response. When true, only primary assets from stacks are returned.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TimeBucketsResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timeline.get_time_buckets(
                bbox="11.075683,49.416711,11.117589,49.454875",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_time_buckets(
            album_id=album_id,
            bbox=bbox,
            is_favorite=is_favorite,
            is_trashed=is_trashed,
            key=key,
            order=order,
            order_by=order_by,
            person_id=person_id,
            slug=slug,
            tag_id=tag_id,
            user_id=user_id,
            visibility=visibility,
            with_coordinates=with_coordinates,
            with_partners=with_partners,
            with_stacked=with_stacked,
            request_options=request_options,
        )
        return _response.data
