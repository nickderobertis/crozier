

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.asset_order import AssetOrder
from ..types.asset_order_by import AssetOrderBy
from ..types.asset_visibility import AssetVisibility
from ..types.time_bucket_asset_response_dto import TimeBucketAssetResponseDto
from ..types.time_buckets_response_dto import TimeBucketsResponseDto
from pydantic import ValidationError


class RawTimelineClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[TimeBucketAssetResponseDto]:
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
        HttpResponse[TimeBucketAssetResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "timeline/bucket",
            method="GET",
            params={
                "albumId": album_id,
                "bbox": bbox,
                "isFavorite": is_favorite,
                "isTrashed": is_trashed,
                "key": key,
                "order": order,
                "orderBy": order_by,
                "personId": person_id,
                "slug": slug,
                "tagId": tag_id,
                "timeBucket": time_bucket,
                "userId": user_id,
                "visibility": visibility,
                "withCoordinates": with_coordinates,
                "withPartners": with_partners,
                "withStacked": with_stacked,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TimeBucketAssetResponseDto,
                    parse_obj_as(
                        type_=TimeBucketAssetResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[typing.List[TimeBucketsResponseDto]]:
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
        HttpResponse[typing.List[TimeBucketsResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "timeline/buckets",
            method="GET",
            params={
                "albumId": album_id,
                "bbox": bbox,
                "isFavorite": is_favorite,
                "isTrashed": is_trashed,
                "key": key,
                "order": order,
                "orderBy": order_by,
                "personId": person_id,
                "slug": slug,
                "tagId": tag_id,
                "userId": user_id,
                "visibility": visibility,
                "withCoordinates": with_coordinates,
                "withPartners": with_partners,
                "withStacked": with_stacked,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[TimeBucketsResponseDto],
                    parse_obj_as(
                        type_=typing.List[TimeBucketsResponseDto],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawTimelineClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[TimeBucketAssetResponseDto]:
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
        AsyncHttpResponse[TimeBucketAssetResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "timeline/bucket",
            method="GET",
            params={
                "albumId": album_id,
                "bbox": bbox,
                "isFavorite": is_favorite,
                "isTrashed": is_trashed,
                "key": key,
                "order": order,
                "orderBy": order_by,
                "personId": person_id,
                "slug": slug,
                "tagId": tag_id,
                "timeBucket": time_bucket,
                "userId": user_id,
                "visibility": visibility,
                "withCoordinates": with_coordinates,
                "withPartners": with_partners,
                "withStacked": with_stacked,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TimeBucketAssetResponseDto,
                    parse_obj_as(
                        type_=TimeBucketAssetResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[typing.List[TimeBucketsResponseDto]]:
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
        AsyncHttpResponse[typing.List[TimeBucketsResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "timeline/buckets",
            method="GET",
            params={
                "albumId": album_id,
                "bbox": bbox,
                "isFavorite": is_favorite,
                "isTrashed": is_trashed,
                "key": key,
                "order": order,
                "orderBy": order_by,
                "personId": person_id,
                "slug": slug,
                "tagId": tag_id,
                "userId": user_id,
                "visibility": visibility,
                "withCoordinates": with_coordinates,
                "withPartners": with_partners,
                "withStacked": with_stacked,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[TimeBucketsResponseDto],
                    parse_obj_as(
                        type_=typing.List[TimeBucketsResponseDto],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
