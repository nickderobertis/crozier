

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.asset_order import AssetOrder
from ..types.asset_response_dto import AssetResponseDto
from ..types.asset_type_enum import AssetTypeEnum
from ..types.asset_visibility import AssetVisibility
from ..types.person_response_dto import PersonResponseDto
from ..types.places_response_dto import PlacesResponseDto
from ..types.search_explore_response_dto import SearchExploreResponseDto
from ..types.search_filter import SearchFilter
from ..types.search_order import SearchOrder
from ..types.search_response_dto import SearchResponseDto
from ..types.search_statistics_response_dto import SearchStatisticsResponseDto
from ..types.search_suggestion_type import SearchSuggestionType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSearchClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_assets_by_city(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AssetResponseDto]]:
        """
        Retrieve a list of assets with each asset belonging to a different city. This endpoint is used on the places pages to show a single thumbnail for each city the user has assets in.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AssetResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "search/cities",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetResponseDto],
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

    def get_explore_data(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[SearchExploreResponseDto]]:
        """
        Retrieve data for the explore section, such as popular people and places.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[SearchExploreResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "search/explore",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SearchExploreResponseDto],
                    parse_obj_as(
                        type_=typing.List[SearchExploreResponseDto],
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

    def large_assets(
        self,
        *,
        album_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        city: typing.Optional[str] = None,
        country: typing.Optional[str] = None,
        created_after: typing.Optional[dt.datetime] = None,
        created_before: typing.Optional[dt.datetime] = None,
        is_encoded: typing.Optional[bool] = None,
        is_favorite: typing.Optional[bool] = None,
        is_motion: typing.Optional[bool] = None,
        is_not_in_album: typing.Optional[bool] = None,
        is_offline: typing.Optional[bool] = None,
        lens_model: typing.Optional[str] = None,
        library_id: typing.Optional[str] = None,
        make: typing.Optional[str] = None,
        min_file_size: typing.Optional[int] = None,
        model: typing.Optional[str] = None,
        ocr: typing.Optional[str] = None,
        person_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        rating: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        state: typing.Optional[str] = None,
        tag_ids: typing.Optional[typing.Sequence[str]] = None,
        taken_after: typing.Optional[dt.datetime] = None,
        taken_before: typing.Optional[dt.datetime] = None,
        trashed_after: typing.Optional[dt.datetime] = None,
        trashed_before: typing.Optional[dt.datetime] = None,
        type: typing.Optional[AssetTypeEnum] = None,
        updated_after: typing.Optional[dt.datetime] = None,
        updated_before: typing.Optional[dt.datetime] = None,
        visibility: typing.Optional[AssetVisibility] = None,
        with_deleted: typing.Optional[bool] = None,
        with_exif: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[AssetResponseDto]]:
        """
        Search for assets that are considered large based on specified criteria.

        Parameters
        ----------
        album_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by album IDs

        city : typing.Optional[str]
            Filter by city name

        country : typing.Optional[str]
            Filter by country name

        created_after : typing.Optional[dt.datetime]
            Filter by creation date (after)

        created_before : typing.Optional[dt.datetime]
            Filter by creation date (before)

        is_encoded : typing.Optional[bool]
            Filter by encoded status

        is_favorite : typing.Optional[bool]
            Filter by favorite status

        is_motion : typing.Optional[bool]
            Filter by motion photo status

        is_not_in_album : typing.Optional[bool]
            Filter assets not in any album

        is_offline : typing.Optional[bool]
            Filter by offline status

        lens_model : typing.Optional[str]
            Filter by lens model

        library_id : typing.Optional[str]
            Library ID to filter by

        make : typing.Optional[str]
            Filter by camera make

        min_file_size : typing.Optional[int]
            Minimum file size in bytes

        model : typing.Optional[str]
            Filter by camera model

        ocr : typing.Optional[str]
            Filter by OCR text content

        person_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by person IDs

        rating : typing.Optional[int]
            Filter by rating [1-5], or null for unrated

        size : typing.Optional[int]
            Number of results to return

        state : typing.Optional[str]
            Filter by state/province name

        tag_ids : typing.Optional[typing.Sequence[str]]
            Filter by tag IDs

        taken_after : typing.Optional[dt.datetime]
            Filter by taken date (after)

        taken_before : typing.Optional[dt.datetime]
            Filter by taken date (before)

        trashed_after : typing.Optional[dt.datetime]
            Filter by trash date (after)

        trashed_before : typing.Optional[dt.datetime]
            Filter by trash date (before)

        type : typing.Optional[AssetTypeEnum]

        updated_after : typing.Optional[dt.datetime]
            Filter by update date (after)

        updated_before : typing.Optional[dt.datetime]
            Filter by update date (before)

        visibility : typing.Optional[AssetVisibility]

        with_deleted : typing.Optional[bool]
            Include deleted assets

        with_exif : typing.Optional[bool]
            Include EXIF data in response

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AssetResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "search/large-assets",
            method="POST",
            params={
                "albumIds": album_ids,
                "city": city,
                "country": country,
                "createdAfter": serialize_datetime(created_after) if created_after is not None else None,
                "createdBefore": serialize_datetime(created_before) if created_before is not None else None,
                "isEncoded": is_encoded,
                "isFavorite": is_favorite,
                "isMotion": is_motion,
                "isNotInAlbum": is_not_in_album,
                "isOffline": is_offline,
                "lensModel": lens_model,
                "libraryId": library_id,
                "make": make,
                "minFileSize": min_file_size,
                "model": model,
                "ocr": ocr,
                "personIds": person_ids,
                "rating": rating,
                "size": size,
                "state": state,
                "tagIds": tag_ids,
                "takenAfter": serialize_datetime(taken_after) if taken_after is not None else None,
                "takenBefore": serialize_datetime(taken_before) if taken_before is not None else None,
                "trashedAfter": serialize_datetime(trashed_after) if trashed_after is not None else None,
                "trashedBefore": serialize_datetime(trashed_before) if trashed_before is not None else None,
                "type": type,
                "updatedAfter": serialize_datetime(updated_after) if updated_after is not None else None,
                "updatedBefore": serialize_datetime(updated_before) if updated_before is not None else None,
                "visibility": visibility,
                "withDeleted": with_deleted,
                "withExif": with_exif,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetResponseDto],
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

    def assets(
        self,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        album_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        checksum: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        created_after: typing.Optional[dt.datetime] = OMIT,
        created_before: typing.Optional[dt.datetime] = OMIT,
        cursor: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        encoded_video_path: typing.Optional[str] = OMIT,
        filter: typing.Optional[SearchFilter] = OMIT,
        id: typing.Optional[str] = OMIT,
        is_encoded: typing.Optional[bool] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        is_motion: typing.Optional[bool] = OMIT,
        is_not_in_album: typing.Optional[bool] = OMIT,
        is_offline: typing.Optional[bool] = OMIT,
        lens_model: typing.Optional[str] = OMIT,
        library_id: typing.Optional[str] = OMIT,
        make: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        ocr: typing.Optional[str] = OMIT,
        order: typing.Optional[AssetOrder] = OMIT,
        order_by: typing.Optional[SearchOrder] = OMIT,
        original_file_name: typing.Optional[str] = OMIT,
        original_path: typing.Optional[str] = OMIT,
        page: typing.Optional[int] = OMIT,
        person_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        preview_path: typing.Optional[str] = OMIT,
        rating: typing.Optional[int] = OMIT,
        size: typing.Optional[int] = OMIT,
        state: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        taken_after: typing.Optional[dt.datetime] = OMIT,
        taken_before: typing.Optional[dt.datetime] = OMIT,
        thumbnail_path: typing.Optional[str] = OMIT,
        trashed_after: typing.Optional[dt.datetime] = OMIT,
        trashed_before: typing.Optional[dt.datetime] = OMIT,
        type: typing.Optional[AssetTypeEnum] = OMIT,
        updated_after: typing.Optional[dt.datetime] = OMIT,
        updated_before: typing.Optional[dt.datetime] = OMIT,
        visibility: typing.Optional[AssetVisibility] = OMIT,
        with_deleted: typing.Optional[bool] = OMIT,
        with_exif: typing.Optional[bool] = OMIT,
        with_people: typing.Optional[bool] = OMIT,
        with_stacked: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SearchResponseDto]:
        """
        Search for assets based on various metadata criteria.

        Parameters
        ----------
        key : typing.Optional[str]

        slug : typing.Optional[str]

        album_ids : typing.Optional[typing.Sequence[str]]
            Filter by album IDs

        checksum : typing.Optional[str]
            Filter by file checksum

        city : typing.Optional[str]
            Filter by city name

        country : typing.Optional[str]
            Filter by country name

        created_after : typing.Optional[dt.datetime]
            Filter by creation date (after)

        created_before : typing.Optional[dt.datetime]
            Filter by creation date (before)

        cursor : typing.Optional[str]
            Cursor for the next page of results

        description : typing.Optional[str]
            Filter by description text

        encoded_video_path : typing.Optional[str]
            Filter by encoded video file path

        filter : typing.Optional[SearchFilter]

        id : typing.Optional[str]
            Filter by asset ID

        is_encoded : typing.Optional[bool]
            Filter by encoded status

        is_favorite : typing.Optional[bool]
            Filter by favorite status

        is_motion : typing.Optional[bool]
            Filter by motion photo status

        is_not_in_album : typing.Optional[bool]
            Filter assets not in any album

        is_offline : typing.Optional[bool]
            Filter by offline status

        lens_model : typing.Optional[str]
            Filter by lens model

        library_id : typing.Optional[str]
            Library ID to filter by

        make : typing.Optional[str]
            Filter by camera make

        model : typing.Optional[str]
            Filter by camera model

        ocr : typing.Optional[str]
            Filter by OCR text content

        order : typing.Optional[AssetOrder]
            Sort order

        order_by : typing.Optional[SearchOrder]

        original_file_name : typing.Optional[str]
            Filter by original file name

        original_path : typing.Optional[str]
            Filter by original file path

        page : typing.Optional[int]
            Page number

        person_ids : typing.Optional[typing.Sequence[str]]
            Filter by person IDs

        preview_path : typing.Optional[str]
            Filter by preview file path

        rating : typing.Optional[int]
            Filter by rating [1-5], or null for unrated

        size : typing.Optional[int]
            Number of results to return

        state : typing.Optional[str]
            Filter by state/province name

        tag_ids : typing.Optional[typing.Sequence[str]]
            Filter by tag IDs

        taken_after : typing.Optional[dt.datetime]
            Filter by taken date (after)

        taken_before : typing.Optional[dt.datetime]
            Filter by taken date (before)

        thumbnail_path : typing.Optional[str]
            Filter by thumbnail file path

        trashed_after : typing.Optional[dt.datetime]
            Filter by trash date (after)

        trashed_before : typing.Optional[dt.datetime]
            Filter by trash date (before)

        type : typing.Optional[AssetTypeEnum]

        updated_after : typing.Optional[dt.datetime]
            Filter by update date (after)

        updated_before : typing.Optional[dt.datetime]
            Filter by update date (before)

        visibility : typing.Optional[AssetVisibility]

        with_deleted : typing.Optional[bool]
            Include deleted assets

        with_exif : typing.Optional[bool]
            Include EXIF data in response

        with_people : typing.Optional[bool]
            Include people data in response

        with_stacked : typing.Optional[bool]
            Include stacked assets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SearchResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "search/metadata",
            method="POST",
            params={
                "key": key,
                "slug": slug,
            },
            json={
                "albumIds": album_ids,
                "checksum": checksum,
                "city": city,
                "country": country,
                "createdAfter": created_after,
                "createdBefore": created_before,
                "cursor": cursor,
                "description": description,
                "encodedVideoPath": encoded_video_path,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=SearchFilter, direction="write"
                ),
                "id": id,
                "isEncoded": is_encoded,
                "isFavorite": is_favorite,
                "isMotion": is_motion,
                "isNotInAlbum": is_not_in_album,
                "isOffline": is_offline,
                "lensModel": lens_model,
                "libraryId": library_id,
                "make": make,
                "model": model,
                "ocr": ocr,
                "order": order,
                "orderBy": convert_and_respect_annotation_metadata(
                    object_=order_by, annotation=SearchOrder, direction="write"
                ),
                "originalFileName": original_file_name,
                "originalPath": original_path,
                "page": page,
                "personIds": person_ids,
                "previewPath": preview_path,
                "rating": rating,
                "size": size,
                "state": state,
                "tagIds": tag_ids,
                "takenAfter": taken_after,
                "takenBefore": taken_before,
                "thumbnailPath": thumbnail_path,
                "trashedAfter": trashed_after,
                "trashedBefore": trashed_before,
                "type": type,
                "updatedAfter": updated_after,
                "updatedBefore": updated_before,
                "visibility": visibility,
                "withDeleted": with_deleted,
                "withExif": with_exif,
                "withPeople": with_people,
                "withStacked": with_stacked,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchResponseDto,
                    parse_obj_as(
                        type_=SearchResponseDto,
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

    def person(
        self,
        *,
        name: str,
        with_hidden: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[PersonResponseDto]]:
        """
        Search for people by name.

        Parameters
        ----------
        name : str
            Person name to search for

        with_hidden : typing.Optional[bool]
            Include hidden people

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[PersonResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "search/person",
            method="GET",
            params={
                "name": name,
                "withHidden": with_hidden,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PersonResponseDto],
                    parse_obj_as(
                        type_=typing.List[PersonResponseDto],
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

    def places(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[PlacesResponseDto]]:
        """
        Search for places by name.

        Parameters
        ----------
        name : str
            Place name to search for

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[PlacesResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "search/places",
            method="GET",
            params={
                "name": name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PlacesResponseDto],
                    parse_obj_as(
                        type_=typing.List[PlacesResponseDto],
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

    def random(
        self,
        *,
        album_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        created_after: typing.Optional[dt.datetime] = OMIT,
        created_before: typing.Optional[dt.datetime] = OMIT,
        filter: typing.Optional[SearchFilter] = OMIT,
        is_encoded: typing.Optional[bool] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        is_motion: typing.Optional[bool] = OMIT,
        is_not_in_album: typing.Optional[bool] = OMIT,
        is_offline: typing.Optional[bool] = OMIT,
        lens_model: typing.Optional[str] = OMIT,
        library_id: typing.Optional[str] = OMIT,
        make: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        ocr: typing.Optional[str] = OMIT,
        person_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        rating: typing.Optional[int] = OMIT,
        size: typing.Optional[int] = OMIT,
        state: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        taken_after: typing.Optional[dt.datetime] = OMIT,
        taken_before: typing.Optional[dt.datetime] = OMIT,
        trashed_after: typing.Optional[dt.datetime] = OMIT,
        trashed_before: typing.Optional[dt.datetime] = OMIT,
        type: typing.Optional[AssetTypeEnum] = OMIT,
        updated_after: typing.Optional[dt.datetime] = OMIT,
        updated_before: typing.Optional[dt.datetime] = OMIT,
        visibility: typing.Optional[AssetVisibility] = OMIT,
        with_deleted: typing.Optional[bool] = OMIT,
        with_exif: typing.Optional[bool] = OMIT,
        with_people: typing.Optional[bool] = OMIT,
        with_stacked: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[AssetResponseDto]]:
        """
        Retrieve a random selection of assets based on the provided criteria.

        Parameters
        ----------
        album_ids : typing.Optional[typing.Sequence[str]]
            Filter by album IDs

        city : typing.Optional[str]
            Filter by city name

        country : typing.Optional[str]
            Filter by country name

        created_after : typing.Optional[dt.datetime]
            Filter by creation date (after)

        created_before : typing.Optional[dt.datetime]
            Filter by creation date (before)

        filter : typing.Optional[SearchFilter]

        is_encoded : typing.Optional[bool]
            Filter by encoded status

        is_favorite : typing.Optional[bool]
            Filter by favorite status

        is_motion : typing.Optional[bool]
            Filter by motion photo status

        is_not_in_album : typing.Optional[bool]
            Filter assets not in any album

        is_offline : typing.Optional[bool]
            Filter by offline status

        lens_model : typing.Optional[str]
            Filter by lens model

        library_id : typing.Optional[str]
            Library ID to filter by

        make : typing.Optional[str]
            Filter by camera make

        model : typing.Optional[str]
            Filter by camera model

        ocr : typing.Optional[str]
            Filter by OCR text content

        person_ids : typing.Optional[typing.Sequence[str]]
            Filter by person IDs

        rating : typing.Optional[int]
            Filter by rating [1-5], or null for unrated

        size : typing.Optional[int]
            Number of results to return

        state : typing.Optional[str]
            Filter by state/province name

        tag_ids : typing.Optional[typing.Sequence[str]]
            Filter by tag IDs

        taken_after : typing.Optional[dt.datetime]
            Filter by taken date (after)

        taken_before : typing.Optional[dt.datetime]
            Filter by taken date (before)

        trashed_after : typing.Optional[dt.datetime]
            Filter by trash date (after)

        trashed_before : typing.Optional[dt.datetime]
            Filter by trash date (before)

        type : typing.Optional[AssetTypeEnum]

        updated_after : typing.Optional[dt.datetime]
            Filter by update date (after)

        updated_before : typing.Optional[dt.datetime]
            Filter by update date (before)

        visibility : typing.Optional[AssetVisibility]

        with_deleted : typing.Optional[bool]
            Include deleted assets

        with_exif : typing.Optional[bool]
            Include EXIF data in response

        with_people : typing.Optional[bool]
            Include people data in response

        with_stacked : typing.Optional[bool]
            Include stacked assets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AssetResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "search/random",
            method="POST",
            json={
                "albumIds": album_ids,
                "city": city,
                "country": country,
                "createdAfter": created_after,
                "createdBefore": created_before,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=SearchFilter, direction="write"
                ),
                "isEncoded": is_encoded,
                "isFavorite": is_favorite,
                "isMotion": is_motion,
                "isNotInAlbum": is_not_in_album,
                "isOffline": is_offline,
                "lensModel": lens_model,
                "libraryId": library_id,
                "make": make,
                "model": model,
                "ocr": ocr,
                "personIds": person_ids,
                "rating": rating,
                "size": size,
                "state": state,
                "tagIds": tag_ids,
                "takenAfter": taken_after,
                "takenBefore": taken_before,
                "trashedAfter": trashed_after,
                "trashedBefore": trashed_before,
                "type": type,
                "updatedAfter": updated_after,
                "updatedBefore": updated_before,
                "visibility": visibility,
                "withDeleted": with_deleted,
                "withExif": with_exif,
                "withPeople": with_people,
                "withStacked": with_stacked,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetResponseDto],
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

    def smart(
        self,
        *,
        album_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        created_after: typing.Optional[dt.datetime] = OMIT,
        created_before: typing.Optional[dt.datetime] = OMIT,
        filter: typing.Optional[SearchFilter] = OMIT,
        is_encoded: typing.Optional[bool] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        is_motion: typing.Optional[bool] = OMIT,
        is_not_in_album: typing.Optional[bool] = OMIT,
        is_offline: typing.Optional[bool] = OMIT,
        language: typing.Optional[str] = OMIT,
        lens_model: typing.Optional[str] = OMIT,
        library_id: typing.Optional[str] = OMIT,
        make: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        ocr: typing.Optional[str] = OMIT,
        page: typing.Optional[int] = OMIT,
        person_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        query: typing.Optional[str] = OMIT,
        query_asset_id: typing.Optional[str] = OMIT,
        rating: typing.Optional[int] = OMIT,
        size: typing.Optional[int] = OMIT,
        state: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        taken_after: typing.Optional[dt.datetime] = OMIT,
        taken_before: typing.Optional[dt.datetime] = OMIT,
        trashed_after: typing.Optional[dt.datetime] = OMIT,
        trashed_before: typing.Optional[dt.datetime] = OMIT,
        type: typing.Optional[AssetTypeEnum] = OMIT,
        updated_after: typing.Optional[dt.datetime] = OMIT,
        updated_before: typing.Optional[dt.datetime] = OMIT,
        visibility: typing.Optional[AssetVisibility] = OMIT,
        with_deleted: typing.Optional[bool] = OMIT,
        with_exif: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SearchResponseDto]:
        """
        Perform a smart search for assets by using machine learning vectors to determine relevance.

        Parameters
        ----------
        album_ids : typing.Optional[typing.Sequence[str]]
            Filter by album IDs

        city : typing.Optional[str]
            Filter by city name

        country : typing.Optional[str]
            Filter by country name

        created_after : typing.Optional[dt.datetime]
            Filter by creation date (after)

        created_before : typing.Optional[dt.datetime]
            Filter by creation date (before)

        filter : typing.Optional[SearchFilter]

        is_encoded : typing.Optional[bool]
            Filter by encoded status

        is_favorite : typing.Optional[bool]
            Filter by favorite status

        is_motion : typing.Optional[bool]
            Filter by motion photo status

        is_not_in_album : typing.Optional[bool]
            Filter assets not in any album

        is_offline : typing.Optional[bool]
            Filter by offline status

        language : typing.Optional[str]
            Search language code

        lens_model : typing.Optional[str]
            Filter by lens model

        library_id : typing.Optional[str]
            Library ID to filter by

        make : typing.Optional[str]
            Filter by camera make

        model : typing.Optional[str]
            Filter by camera model

        ocr : typing.Optional[str]
            Filter by OCR text content

        page : typing.Optional[int]
            Page number

        person_ids : typing.Optional[typing.Sequence[str]]
            Filter by person IDs

        query : typing.Optional[str]
            Natural language search query

        query_asset_id : typing.Optional[str]
            Asset ID to use as search reference

        rating : typing.Optional[int]
            Filter by rating [1-5], or null for unrated

        size : typing.Optional[int]
            Number of results to return

        state : typing.Optional[str]
            Filter by state/province name

        tag_ids : typing.Optional[typing.Sequence[str]]
            Filter by tag IDs

        taken_after : typing.Optional[dt.datetime]
            Filter by taken date (after)

        taken_before : typing.Optional[dt.datetime]
            Filter by taken date (before)

        trashed_after : typing.Optional[dt.datetime]
            Filter by trash date (after)

        trashed_before : typing.Optional[dt.datetime]
            Filter by trash date (before)

        type : typing.Optional[AssetTypeEnum]

        updated_after : typing.Optional[dt.datetime]
            Filter by update date (after)

        updated_before : typing.Optional[dt.datetime]
            Filter by update date (before)

        visibility : typing.Optional[AssetVisibility]

        with_deleted : typing.Optional[bool]
            Include deleted assets

        with_exif : typing.Optional[bool]
            Include EXIF data in response

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SearchResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "search/smart",
            method="POST",
            json={
                "albumIds": album_ids,
                "city": city,
                "country": country,
                "createdAfter": created_after,
                "createdBefore": created_before,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=SearchFilter, direction="write"
                ),
                "isEncoded": is_encoded,
                "isFavorite": is_favorite,
                "isMotion": is_motion,
                "isNotInAlbum": is_not_in_album,
                "isOffline": is_offline,
                "language": language,
                "lensModel": lens_model,
                "libraryId": library_id,
                "make": make,
                "model": model,
                "ocr": ocr,
                "page": page,
                "personIds": person_ids,
                "query": query,
                "queryAssetId": query_asset_id,
                "rating": rating,
                "size": size,
                "state": state,
                "tagIds": tag_ids,
                "takenAfter": taken_after,
                "takenBefore": taken_before,
                "trashedAfter": trashed_after,
                "trashedBefore": trashed_before,
                "type": type,
                "updatedAfter": updated_after,
                "updatedBefore": updated_before,
                "visibility": visibility,
                "withDeleted": with_deleted,
                "withExif": with_exif,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchResponseDto,
                    parse_obj_as(
                        type_=SearchResponseDto,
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

    def asset_statistics(
        self,
        *,
        album_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        created_after: typing.Optional[dt.datetime] = OMIT,
        created_before: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        filter: typing.Optional[SearchFilter] = OMIT,
        is_encoded: typing.Optional[bool] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        is_motion: typing.Optional[bool] = OMIT,
        is_not_in_album: typing.Optional[bool] = OMIT,
        is_offline: typing.Optional[bool] = OMIT,
        lens_model: typing.Optional[str] = OMIT,
        library_id: typing.Optional[str] = OMIT,
        make: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        ocr: typing.Optional[str] = OMIT,
        person_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        rating: typing.Optional[int] = OMIT,
        state: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        taken_after: typing.Optional[dt.datetime] = OMIT,
        taken_before: typing.Optional[dt.datetime] = OMIT,
        trashed_after: typing.Optional[dt.datetime] = OMIT,
        trashed_before: typing.Optional[dt.datetime] = OMIT,
        type: typing.Optional[AssetTypeEnum] = OMIT,
        updated_after: typing.Optional[dt.datetime] = OMIT,
        updated_before: typing.Optional[dt.datetime] = OMIT,
        visibility: typing.Optional[AssetVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SearchStatisticsResponseDto]:
        """
        Retrieve statistical data about assets based on search criteria, such as the total matching count.

        Parameters
        ----------
        album_ids : typing.Optional[typing.Sequence[str]]
            Filter by album IDs

        city : typing.Optional[str]
            Filter by city name

        country : typing.Optional[str]
            Filter by country name

        created_after : typing.Optional[dt.datetime]
            Filter by creation date (after)

        created_before : typing.Optional[dt.datetime]
            Filter by creation date (before)

        description : typing.Optional[str]
            Filter by description text

        filter : typing.Optional[SearchFilter]

        is_encoded : typing.Optional[bool]
            Filter by encoded status

        is_favorite : typing.Optional[bool]
            Filter by favorite status

        is_motion : typing.Optional[bool]
            Filter by motion photo status

        is_not_in_album : typing.Optional[bool]
            Filter assets not in any album

        is_offline : typing.Optional[bool]
            Filter by offline status

        lens_model : typing.Optional[str]
            Filter by lens model

        library_id : typing.Optional[str]
            Library ID to filter by

        make : typing.Optional[str]
            Filter by camera make

        model : typing.Optional[str]
            Filter by camera model

        ocr : typing.Optional[str]
            Filter by OCR text content

        person_ids : typing.Optional[typing.Sequence[str]]
            Filter by person IDs

        rating : typing.Optional[int]
            Filter by rating [1-5], or null for unrated

        state : typing.Optional[str]
            Filter by state/province name

        tag_ids : typing.Optional[typing.Sequence[str]]
            Filter by tag IDs

        taken_after : typing.Optional[dt.datetime]
            Filter by taken date (after)

        taken_before : typing.Optional[dt.datetime]
            Filter by taken date (before)

        trashed_after : typing.Optional[dt.datetime]
            Filter by trash date (after)

        trashed_before : typing.Optional[dt.datetime]
            Filter by trash date (before)

        type : typing.Optional[AssetTypeEnum]

        updated_after : typing.Optional[dt.datetime]
            Filter by update date (after)

        updated_before : typing.Optional[dt.datetime]
            Filter by update date (before)

        visibility : typing.Optional[AssetVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SearchStatisticsResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "search/statistics",
            method="POST",
            json={
                "albumIds": album_ids,
                "city": city,
                "country": country,
                "createdAfter": created_after,
                "createdBefore": created_before,
                "description": description,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=SearchFilter, direction="write"
                ),
                "isEncoded": is_encoded,
                "isFavorite": is_favorite,
                "isMotion": is_motion,
                "isNotInAlbum": is_not_in_album,
                "isOffline": is_offline,
                "lensModel": lens_model,
                "libraryId": library_id,
                "make": make,
                "model": model,
                "ocr": ocr,
                "personIds": person_ids,
                "rating": rating,
                "state": state,
                "tagIds": tag_ids,
                "takenAfter": taken_after,
                "takenBefore": taken_before,
                "trashedAfter": trashed_after,
                "trashedBefore": trashed_before,
                "type": type,
                "updatedAfter": updated_after,
                "updatedBefore": updated_before,
                "visibility": visibility,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchStatisticsResponseDto,
                    parse_obj_as(
                        type_=SearchStatisticsResponseDto,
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

    def get_search_suggestions(
        self,
        *,
        type: SearchSuggestionType,
        country: typing.Optional[str] = None,
        include_null: typing.Optional[bool] = None,
        lens_model: typing.Optional[str] = None,
        make: typing.Optional[str] = None,
        model: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[str]]:
        """
        Retrieve search suggestions based on partial input. This endpoint is used for typeahead search features.

        Parameters
        ----------
        type : SearchSuggestionType

        country : typing.Optional[str]
            Filter by country

        include_null : typing.Optional[bool]
            Include null values in suggestions

        lens_model : typing.Optional[str]
            Filter by lens model

        make : typing.Optional[str]
            Filter by camera make

        model : typing.Optional[str]
            Filter by camera model

        state : typing.Optional[str]
            Filter by state/province

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[str]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "search/suggestions",
            method="GET",
            params={
                "country": country,
                "includeNull": include_null,
                "lensModel": lens_model,
                "make": make,
                "model": model,
                "state": state,
                "type": type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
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


class AsyncRawSearchClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_assets_by_city(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AssetResponseDto]]:
        """
        Retrieve a list of assets with each asset belonging to a different city. This endpoint is used on the places pages to show a single thumbnail for each city the user has assets in.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AssetResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "search/cities",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetResponseDto],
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

    async def get_explore_data(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[SearchExploreResponseDto]]:
        """
        Retrieve data for the explore section, such as popular people and places.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[SearchExploreResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "search/explore",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SearchExploreResponseDto],
                    parse_obj_as(
                        type_=typing.List[SearchExploreResponseDto],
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

    async def large_assets(
        self,
        *,
        album_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        city: typing.Optional[str] = None,
        country: typing.Optional[str] = None,
        created_after: typing.Optional[dt.datetime] = None,
        created_before: typing.Optional[dt.datetime] = None,
        is_encoded: typing.Optional[bool] = None,
        is_favorite: typing.Optional[bool] = None,
        is_motion: typing.Optional[bool] = None,
        is_not_in_album: typing.Optional[bool] = None,
        is_offline: typing.Optional[bool] = None,
        lens_model: typing.Optional[str] = None,
        library_id: typing.Optional[str] = None,
        make: typing.Optional[str] = None,
        min_file_size: typing.Optional[int] = None,
        model: typing.Optional[str] = None,
        ocr: typing.Optional[str] = None,
        person_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        rating: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        state: typing.Optional[str] = None,
        tag_ids: typing.Optional[typing.Sequence[str]] = None,
        taken_after: typing.Optional[dt.datetime] = None,
        taken_before: typing.Optional[dt.datetime] = None,
        trashed_after: typing.Optional[dt.datetime] = None,
        trashed_before: typing.Optional[dt.datetime] = None,
        type: typing.Optional[AssetTypeEnum] = None,
        updated_after: typing.Optional[dt.datetime] = None,
        updated_before: typing.Optional[dt.datetime] = None,
        visibility: typing.Optional[AssetVisibility] = None,
        with_deleted: typing.Optional[bool] = None,
        with_exif: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[AssetResponseDto]]:
        """
        Search for assets that are considered large based on specified criteria.

        Parameters
        ----------
        album_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by album IDs

        city : typing.Optional[str]
            Filter by city name

        country : typing.Optional[str]
            Filter by country name

        created_after : typing.Optional[dt.datetime]
            Filter by creation date (after)

        created_before : typing.Optional[dt.datetime]
            Filter by creation date (before)

        is_encoded : typing.Optional[bool]
            Filter by encoded status

        is_favorite : typing.Optional[bool]
            Filter by favorite status

        is_motion : typing.Optional[bool]
            Filter by motion photo status

        is_not_in_album : typing.Optional[bool]
            Filter assets not in any album

        is_offline : typing.Optional[bool]
            Filter by offline status

        lens_model : typing.Optional[str]
            Filter by lens model

        library_id : typing.Optional[str]
            Library ID to filter by

        make : typing.Optional[str]
            Filter by camera make

        min_file_size : typing.Optional[int]
            Minimum file size in bytes

        model : typing.Optional[str]
            Filter by camera model

        ocr : typing.Optional[str]
            Filter by OCR text content

        person_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by person IDs

        rating : typing.Optional[int]
            Filter by rating [1-5], or null for unrated

        size : typing.Optional[int]
            Number of results to return

        state : typing.Optional[str]
            Filter by state/province name

        tag_ids : typing.Optional[typing.Sequence[str]]
            Filter by tag IDs

        taken_after : typing.Optional[dt.datetime]
            Filter by taken date (after)

        taken_before : typing.Optional[dt.datetime]
            Filter by taken date (before)

        trashed_after : typing.Optional[dt.datetime]
            Filter by trash date (after)

        trashed_before : typing.Optional[dt.datetime]
            Filter by trash date (before)

        type : typing.Optional[AssetTypeEnum]

        updated_after : typing.Optional[dt.datetime]
            Filter by update date (after)

        updated_before : typing.Optional[dt.datetime]
            Filter by update date (before)

        visibility : typing.Optional[AssetVisibility]

        with_deleted : typing.Optional[bool]
            Include deleted assets

        with_exif : typing.Optional[bool]
            Include EXIF data in response

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AssetResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "search/large-assets",
            method="POST",
            params={
                "albumIds": album_ids,
                "city": city,
                "country": country,
                "createdAfter": serialize_datetime(created_after) if created_after is not None else None,
                "createdBefore": serialize_datetime(created_before) if created_before is not None else None,
                "isEncoded": is_encoded,
                "isFavorite": is_favorite,
                "isMotion": is_motion,
                "isNotInAlbum": is_not_in_album,
                "isOffline": is_offline,
                "lensModel": lens_model,
                "libraryId": library_id,
                "make": make,
                "minFileSize": min_file_size,
                "model": model,
                "ocr": ocr,
                "personIds": person_ids,
                "rating": rating,
                "size": size,
                "state": state,
                "tagIds": tag_ids,
                "takenAfter": serialize_datetime(taken_after) if taken_after is not None else None,
                "takenBefore": serialize_datetime(taken_before) if taken_before is not None else None,
                "trashedAfter": serialize_datetime(trashed_after) if trashed_after is not None else None,
                "trashedBefore": serialize_datetime(trashed_before) if trashed_before is not None else None,
                "type": type,
                "updatedAfter": serialize_datetime(updated_after) if updated_after is not None else None,
                "updatedBefore": serialize_datetime(updated_before) if updated_before is not None else None,
                "visibility": visibility,
                "withDeleted": with_deleted,
                "withExif": with_exif,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetResponseDto],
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

    async def assets(
        self,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        album_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        checksum: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        created_after: typing.Optional[dt.datetime] = OMIT,
        created_before: typing.Optional[dt.datetime] = OMIT,
        cursor: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        encoded_video_path: typing.Optional[str] = OMIT,
        filter: typing.Optional[SearchFilter] = OMIT,
        id: typing.Optional[str] = OMIT,
        is_encoded: typing.Optional[bool] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        is_motion: typing.Optional[bool] = OMIT,
        is_not_in_album: typing.Optional[bool] = OMIT,
        is_offline: typing.Optional[bool] = OMIT,
        lens_model: typing.Optional[str] = OMIT,
        library_id: typing.Optional[str] = OMIT,
        make: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        ocr: typing.Optional[str] = OMIT,
        order: typing.Optional[AssetOrder] = OMIT,
        order_by: typing.Optional[SearchOrder] = OMIT,
        original_file_name: typing.Optional[str] = OMIT,
        original_path: typing.Optional[str] = OMIT,
        page: typing.Optional[int] = OMIT,
        person_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        preview_path: typing.Optional[str] = OMIT,
        rating: typing.Optional[int] = OMIT,
        size: typing.Optional[int] = OMIT,
        state: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        taken_after: typing.Optional[dt.datetime] = OMIT,
        taken_before: typing.Optional[dt.datetime] = OMIT,
        thumbnail_path: typing.Optional[str] = OMIT,
        trashed_after: typing.Optional[dt.datetime] = OMIT,
        trashed_before: typing.Optional[dt.datetime] = OMIT,
        type: typing.Optional[AssetTypeEnum] = OMIT,
        updated_after: typing.Optional[dt.datetime] = OMIT,
        updated_before: typing.Optional[dt.datetime] = OMIT,
        visibility: typing.Optional[AssetVisibility] = OMIT,
        with_deleted: typing.Optional[bool] = OMIT,
        with_exif: typing.Optional[bool] = OMIT,
        with_people: typing.Optional[bool] = OMIT,
        with_stacked: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SearchResponseDto]:
        """
        Search for assets based on various metadata criteria.

        Parameters
        ----------
        key : typing.Optional[str]

        slug : typing.Optional[str]

        album_ids : typing.Optional[typing.Sequence[str]]
            Filter by album IDs

        checksum : typing.Optional[str]
            Filter by file checksum

        city : typing.Optional[str]
            Filter by city name

        country : typing.Optional[str]
            Filter by country name

        created_after : typing.Optional[dt.datetime]
            Filter by creation date (after)

        created_before : typing.Optional[dt.datetime]
            Filter by creation date (before)

        cursor : typing.Optional[str]
            Cursor for the next page of results

        description : typing.Optional[str]
            Filter by description text

        encoded_video_path : typing.Optional[str]
            Filter by encoded video file path

        filter : typing.Optional[SearchFilter]

        id : typing.Optional[str]
            Filter by asset ID

        is_encoded : typing.Optional[bool]
            Filter by encoded status

        is_favorite : typing.Optional[bool]
            Filter by favorite status

        is_motion : typing.Optional[bool]
            Filter by motion photo status

        is_not_in_album : typing.Optional[bool]
            Filter assets not in any album

        is_offline : typing.Optional[bool]
            Filter by offline status

        lens_model : typing.Optional[str]
            Filter by lens model

        library_id : typing.Optional[str]
            Library ID to filter by

        make : typing.Optional[str]
            Filter by camera make

        model : typing.Optional[str]
            Filter by camera model

        ocr : typing.Optional[str]
            Filter by OCR text content

        order : typing.Optional[AssetOrder]
            Sort order

        order_by : typing.Optional[SearchOrder]

        original_file_name : typing.Optional[str]
            Filter by original file name

        original_path : typing.Optional[str]
            Filter by original file path

        page : typing.Optional[int]
            Page number

        person_ids : typing.Optional[typing.Sequence[str]]
            Filter by person IDs

        preview_path : typing.Optional[str]
            Filter by preview file path

        rating : typing.Optional[int]
            Filter by rating [1-5], or null for unrated

        size : typing.Optional[int]
            Number of results to return

        state : typing.Optional[str]
            Filter by state/province name

        tag_ids : typing.Optional[typing.Sequence[str]]
            Filter by tag IDs

        taken_after : typing.Optional[dt.datetime]
            Filter by taken date (after)

        taken_before : typing.Optional[dt.datetime]
            Filter by taken date (before)

        thumbnail_path : typing.Optional[str]
            Filter by thumbnail file path

        trashed_after : typing.Optional[dt.datetime]
            Filter by trash date (after)

        trashed_before : typing.Optional[dt.datetime]
            Filter by trash date (before)

        type : typing.Optional[AssetTypeEnum]

        updated_after : typing.Optional[dt.datetime]
            Filter by update date (after)

        updated_before : typing.Optional[dt.datetime]
            Filter by update date (before)

        visibility : typing.Optional[AssetVisibility]

        with_deleted : typing.Optional[bool]
            Include deleted assets

        with_exif : typing.Optional[bool]
            Include EXIF data in response

        with_people : typing.Optional[bool]
            Include people data in response

        with_stacked : typing.Optional[bool]
            Include stacked assets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SearchResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "search/metadata",
            method="POST",
            params={
                "key": key,
                "slug": slug,
            },
            json={
                "albumIds": album_ids,
                "checksum": checksum,
                "city": city,
                "country": country,
                "createdAfter": created_after,
                "createdBefore": created_before,
                "cursor": cursor,
                "description": description,
                "encodedVideoPath": encoded_video_path,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=SearchFilter, direction="write"
                ),
                "id": id,
                "isEncoded": is_encoded,
                "isFavorite": is_favorite,
                "isMotion": is_motion,
                "isNotInAlbum": is_not_in_album,
                "isOffline": is_offline,
                "lensModel": lens_model,
                "libraryId": library_id,
                "make": make,
                "model": model,
                "ocr": ocr,
                "order": order,
                "orderBy": convert_and_respect_annotation_metadata(
                    object_=order_by, annotation=SearchOrder, direction="write"
                ),
                "originalFileName": original_file_name,
                "originalPath": original_path,
                "page": page,
                "personIds": person_ids,
                "previewPath": preview_path,
                "rating": rating,
                "size": size,
                "state": state,
                "tagIds": tag_ids,
                "takenAfter": taken_after,
                "takenBefore": taken_before,
                "thumbnailPath": thumbnail_path,
                "trashedAfter": trashed_after,
                "trashedBefore": trashed_before,
                "type": type,
                "updatedAfter": updated_after,
                "updatedBefore": updated_before,
                "visibility": visibility,
                "withDeleted": with_deleted,
                "withExif": with_exif,
                "withPeople": with_people,
                "withStacked": with_stacked,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchResponseDto,
                    parse_obj_as(
                        type_=SearchResponseDto,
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

    async def person(
        self,
        *,
        name: str,
        with_hidden: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[PersonResponseDto]]:
        """
        Search for people by name.

        Parameters
        ----------
        name : str
            Person name to search for

        with_hidden : typing.Optional[bool]
            Include hidden people

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[PersonResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "search/person",
            method="GET",
            params={
                "name": name,
                "withHidden": with_hidden,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PersonResponseDto],
                    parse_obj_as(
                        type_=typing.List[PersonResponseDto],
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

    async def places(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[PlacesResponseDto]]:
        """
        Search for places by name.

        Parameters
        ----------
        name : str
            Place name to search for

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[PlacesResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "search/places",
            method="GET",
            params={
                "name": name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PlacesResponseDto],
                    parse_obj_as(
                        type_=typing.List[PlacesResponseDto],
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

    async def random(
        self,
        *,
        album_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        created_after: typing.Optional[dt.datetime] = OMIT,
        created_before: typing.Optional[dt.datetime] = OMIT,
        filter: typing.Optional[SearchFilter] = OMIT,
        is_encoded: typing.Optional[bool] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        is_motion: typing.Optional[bool] = OMIT,
        is_not_in_album: typing.Optional[bool] = OMIT,
        is_offline: typing.Optional[bool] = OMIT,
        lens_model: typing.Optional[str] = OMIT,
        library_id: typing.Optional[str] = OMIT,
        make: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        ocr: typing.Optional[str] = OMIT,
        person_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        rating: typing.Optional[int] = OMIT,
        size: typing.Optional[int] = OMIT,
        state: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        taken_after: typing.Optional[dt.datetime] = OMIT,
        taken_before: typing.Optional[dt.datetime] = OMIT,
        trashed_after: typing.Optional[dt.datetime] = OMIT,
        trashed_before: typing.Optional[dt.datetime] = OMIT,
        type: typing.Optional[AssetTypeEnum] = OMIT,
        updated_after: typing.Optional[dt.datetime] = OMIT,
        updated_before: typing.Optional[dt.datetime] = OMIT,
        visibility: typing.Optional[AssetVisibility] = OMIT,
        with_deleted: typing.Optional[bool] = OMIT,
        with_exif: typing.Optional[bool] = OMIT,
        with_people: typing.Optional[bool] = OMIT,
        with_stacked: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[AssetResponseDto]]:
        """
        Retrieve a random selection of assets based on the provided criteria.

        Parameters
        ----------
        album_ids : typing.Optional[typing.Sequence[str]]
            Filter by album IDs

        city : typing.Optional[str]
            Filter by city name

        country : typing.Optional[str]
            Filter by country name

        created_after : typing.Optional[dt.datetime]
            Filter by creation date (after)

        created_before : typing.Optional[dt.datetime]
            Filter by creation date (before)

        filter : typing.Optional[SearchFilter]

        is_encoded : typing.Optional[bool]
            Filter by encoded status

        is_favorite : typing.Optional[bool]
            Filter by favorite status

        is_motion : typing.Optional[bool]
            Filter by motion photo status

        is_not_in_album : typing.Optional[bool]
            Filter assets not in any album

        is_offline : typing.Optional[bool]
            Filter by offline status

        lens_model : typing.Optional[str]
            Filter by lens model

        library_id : typing.Optional[str]
            Library ID to filter by

        make : typing.Optional[str]
            Filter by camera make

        model : typing.Optional[str]
            Filter by camera model

        ocr : typing.Optional[str]
            Filter by OCR text content

        person_ids : typing.Optional[typing.Sequence[str]]
            Filter by person IDs

        rating : typing.Optional[int]
            Filter by rating [1-5], or null for unrated

        size : typing.Optional[int]
            Number of results to return

        state : typing.Optional[str]
            Filter by state/province name

        tag_ids : typing.Optional[typing.Sequence[str]]
            Filter by tag IDs

        taken_after : typing.Optional[dt.datetime]
            Filter by taken date (after)

        taken_before : typing.Optional[dt.datetime]
            Filter by taken date (before)

        trashed_after : typing.Optional[dt.datetime]
            Filter by trash date (after)

        trashed_before : typing.Optional[dt.datetime]
            Filter by trash date (before)

        type : typing.Optional[AssetTypeEnum]

        updated_after : typing.Optional[dt.datetime]
            Filter by update date (after)

        updated_before : typing.Optional[dt.datetime]
            Filter by update date (before)

        visibility : typing.Optional[AssetVisibility]

        with_deleted : typing.Optional[bool]
            Include deleted assets

        with_exif : typing.Optional[bool]
            Include EXIF data in response

        with_people : typing.Optional[bool]
            Include people data in response

        with_stacked : typing.Optional[bool]
            Include stacked assets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AssetResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "search/random",
            method="POST",
            json={
                "albumIds": album_ids,
                "city": city,
                "country": country,
                "createdAfter": created_after,
                "createdBefore": created_before,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=SearchFilter, direction="write"
                ),
                "isEncoded": is_encoded,
                "isFavorite": is_favorite,
                "isMotion": is_motion,
                "isNotInAlbum": is_not_in_album,
                "isOffline": is_offline,
                "lensModel": lens_model,
                "libraryId": library_id,
                "make": make,
                "model": model,
                "ocr": ocr,
                "personIds": person_ids,
                "rating": rating,
                "size": size,
                "state": state,
                "tagIds": tag_ids,
                "takenAfter": taken_after,
                "takenBefore": taken_before,
                "trashedAfter": trashed_after,
                "trashedBefore": trashed_before,
                "type": type,
                "updatedAfter": updated_after,
                "updatedBefore": updated_before,
                "visibility": visibility,
                "withDeleted": with_deleted,
                "withExif": with_exif,
                "withPeople": with_people,
                "withStacked": with_stacked,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetResponseDto],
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

    async def smart(
        self,
        *,
        album_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        created_after: typing.Optional[dt.datetime] = OMIT,
        created_before: typing.Optional[dt.datetime] = OMIT,
        filter: typing.Optional[SearchFilter] = OMIT,
        is_encoded: typing.Optional[bool] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        is_motion: typing.Optional[bool] = OMIT,
        is_not_in_album: typing.Optional[bool] = OMIT,
        is_offline: typing.Optional[bool] = OMIT,
        language: typing.Optional[str] = OMIT,
        lens_model: typing.Optional[str] = OMIT,
        library_id: typing.Optional[str] = OMIT,
        make: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        ocr: typing.Optional[str] = OMIT,
        page: typing.Optional[int] = OMIT,
        person_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        query: typing.Optional[str] = OMIT,
        query_asset_id: typing.Optional[str] = OMIT,
        rating: typing.Optional[int] = OMIT,
        size: typing.Optional[int] = OMIT,
        state: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        taken_after: typing.Optional[dt.datetime] = OMIT,
        taken_before: typing.Optional[dt.datetime] = OMIT,
        trashed_after: typing.Optional[dt.datetime] = OMIT,
        trashed_before: typing.Optional[dt.datetime] = OMIT,
        type: typing.Optional[AssetTypeEnum] = OMIT,
        updated_after: typing.Optional[dt.datetime] = OMIT,
        updated_before: typing.Optional[dt.datetime] = OMIT,
        visibility: typing.Optional[AssetVisibility] = OMIT,
        with_deleted: typing.Optional[bool] = OMIT,
        with_exif: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SearchResponseDto]:
        """
        Perform a smart search for assets by using machine learning vectors to determine relevance.

        Parameters
        ----------
        album_ids : typing.Optional[typing.Sequence[str]]
            Filter by album IDs

        city : typing.Optional[str]
            Filter by city name

        country : typing.Optional[str]
            Filter by country name

        created_after : typing.Optional[dt.datetime]
            Filter by creation date (after)

        created_before : typing.Optional[dt.datetime]
            Filter by creation date (before)

        filter : typing.Optional[SearchFilter]

        is_encoded : typing.Optional[bool]
            Filter by encoded status

        is_favorite : typing.Optional[bool]
            Filter by favorite status

        is_motion : typing.Optional[bool]
            Filter by motion photo status

        is_not_in_album : typing.Optional[bool]
            Filter assets not in any album

        is_offline : typing.Optional[bool]
            Filter by offline status

        language : typing.Optional[str]
            Search language code

        lens_model : typing.Optional[str]
            Filter by lens model

        library_id : typing.Optional[str]
            Library ID to filter by

        make : typing.Optional[str]
            Filter by camera make

        model : typing.Optional[str]
            Filter by camera model

        ocr : typing.Optional[str]
            Filter by OCR text content

        page : typing.Optional[int]
            Page number

        person_ids : typing.Optional[typing.Sequence[str]]
            Filter by person IDs

        query : typing.Optional[str]
            Natural language search query

        query_asset_id : typing.Optional[str]
            Asset ID to use as search reference

        rating : typing.Optional[int]
            Filter by rating [1-5], or null for unrated

        size : typing.Optional[int]
            Number of results to return

        state : typing.Optional[str]
            Filter by state/province name

        tag_ids : typing.Optional[typing.Sequence[str]]
            Filter by tag IDs

        taken_after : typing.Optional[dt.datetime]
            Filter by taken date (after)

        taken_before : typing.Optional[dt.datetime]
            Filter by taken date (before)

        trashed_after : typing.Optional[dt.datetime]
            Filter by trash date (after)

        trashed_before : typing.Optional[dt.datetime]
            Filter by trash date (before)

        type : typing.Optional[AssetTypeEnum]

        updated_after : typing.Optional[dt.datetime]
            Filter by update date (after)

        updated_before : typing.Optional[dt.datetime]
            Filter by update date (before)

        visibility : typing.Optional[AssetVisibility]

        with_deleted : typing.Optional[bool]
            Include deleted assets

        with_exif : typing.Optional[bool]
            Include EXIF data in response

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SearchResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "search/smart",
            method="POST",
            json={
                "albumIds": album_ids,
                "city": city,
                "country": country,
                "createdAfter": created_after,
                "createdBefore": created_before,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=SearchFilter, direction="write"
                ),
                "isEncoded": is_encoded,
                "isFavorite": is_favorite,
                "isMotion": is_motion,
                "isNotInAlbum": is_not_in_album,
                "isOffline": is_offline,
                "language": language,
                "lensModel": lens_model,
                "libraryId": library_id,
                "make": make,
                "model": model,
                "ocr": ocr,
                "page": page,
                "personIds": person_ids,
                "query": query,
                "queryAssetId": query_asset_id,
                "rating": rating,
                "size": size,
                "state": state,
                "tagIds": tag_ids,
                "takenAfter": taken_after,
                "takenBefore": taken_before,
                "trashedAfter": trashed_after,
                "trashedBefore": trashed_before,
                "type": type,
                "updatedAfter": updated_after,
                "updatedBefore": updated_before,
                "visibility": visibility,
                "withDeleted": with_deleted,
                "withExif": with_exif,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchResponseDto,
                    parse_obj_as(
                        type_=SearchResponseDto,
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

    async def asset_statistics(
        self,
        *,
        album_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        created_after: typing.Optional[dt.datetime] = OMIT,
        created_before: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        filter: typing.Optional[SearchFilter] = OMIT,
        is_encoded: typing.Optional[bool] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        is_motion: typing.Optional[bool] = OMIT,
        is_not_in_album: typing.Optional[bool] = OMIT,
        is_offline: typing.Optional[bool] = OMIT,
        lens_model: typing.Optional[str] = OMIT,
        library_id: typing.Optional[str] = OMIT,
        make: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        ocr: typing.Optional[str] = OMIT,
        person_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        rating: typing.Optional[int] = OMIT,
        state: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        taken_after: typing.Optional[dt.datetime] = OMIT,
        taken_before: typing.Optional[dt.datetime] = OMIT,
        trashed_after: typing.Optional[dt.datetime] = OMIT,
        trashed_before: typing.Optional[dt.datetime] = OMIT,
        type: typing.Optional[AssetTypeEnum] = OMIT,
        updated_after: typing.Optional[dt.datetime] = OMIT,
        updated_before: typing.Optional[dt.datetime] = OMIT,
        visibility: typing.Optional[AssetVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SearchStatisticsResponseDto]:
        """
        Retrieve statistical data about assets based on search criteria, such as the total matching count.

        Parameters
        ----------
        album_ids : typing.Optional[typing.Sequence[str]]
            Filter by album IDs

        city : typing.Optional[str]
            Filter by city name

        country : typing.Optional[str]
            Filter by country name

        created_after : typing.Optional[dt.datetime]
            Filter by creation date (after)

        created_before : typing.Optional[dt.datetime]
            Filter by creation date (before)

        description : typing.Optional[str]
            Filter by description text

        filter : typing.Optional[SearchFilter]

        is_encoded : typing.Optional[bool]
            Filter by encoded status

        is_favorite : typing.Optional[bool]
            Filter by favorite status

        is_motion : typing.Optional[bool]
            Filter by motion photo status

        is_not_in_album : typing.Optional[bool]
            Filter assets not in any album

        is_offline : typing.Optional[bool]
            Filter by offline status

        lens_model : typing.Optional[str]
            Filter by lens model

        library_id : typing.Optional[str]
            Library ID to filter by

        make : typing.Optional[str]
            Filter by camera make

        model : typing.Optional[str]
            Filter by camera model

        ocr : typing.Optional[str]
            Filter by OCR text content

        person_ids : typing.Optional[typing.Sequence[str]]
            Filter by person IDs

        rating : typing.Optional[int]
            Filter by rating [1-5], or null for unrated

        state : typing.Optional[str]
            Filter by state/province name

        tag_ids : typing.Optional[typing.Sequence[str]]
            Filter by tag IDs

        taken_after : typing.Optional[dt.datetime]
            Filter by taken date (after)

        taken_before : typing.Optional[dt.datetime]
            Filter by taken date (before)

        trashed_after : typing.Optional[dt.datetime]
            Filter by trash date (after)

        trashed_before : typing.Optional[dt.datetime]
            Filter by trash date (before)

        type : typing.Optional[AssetTypeEnum]

        updated_after : typing.Optional[dt.datetime]
            Filter by update date (after)

        updated_before : typing.Optional[dt.datetime]
            Filter by update date (before)

        visibility : typing.Optional[AssetVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SearchStatisticsResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "search/statistics",
            method="POST",
            json={
                "albumIds": album_ids,
                "city": city,
                "country": country,
                "createdAfter": created_after,
                "createdBefore": created_before,
                "description": description,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=SearchFilter, direction="write"
                ),
                "isEncoded": is_encoded,
                "isFavorite": is_favorite,
                "isMotion": is_motion,
                "isNotInAlbum": is_not_in_album,
                "isOffline": is_offline,
                "lensModel": lens_model,
                "libraryId": library_id,
                "make": make,
                "model": model,
                "ocr": ocr,
                "personIds": person_ids,
                "rating": rating,
                "state": state,
                "tagIds": tag_ids,
                "takenAfter": taken_after,
                "takenBefore": taken_before,
                "trashedAfter": trashed_after,
                "trashedBefore": trashed_before,
                "type": type,
                "updatedAfter": updated_after,
                "updatedBefore": updated_before,
                "visibility": visibility,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchStatisticsResponseDto,
                    parse_obj_as(
                        type_=SearchStatisticsResponseDto,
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

    async def get_search_suggestions(
        self,
        *,
        type: SearchSuggestionType,
        country: typing.Optional[str] = None,
        include_null: typing.Optional[bool] = None,
        lens_model: typing.Optional[str] = None,
        make: typing.Optional[str] = None,
        model: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[str]]:
        """
        Retrieve search suggestions based on partial input. This endpoint is used for typeahead search features.

        Parameters
        ----------
        type : SearchSuggestionType

        country : typing.Optional[str]
            Filter by country

        include_null : typing.Optional[bool]
            Include null values in suggestions

        lens_model : typing.Optional[str]
            Filter by lens model

        make : typing.Optional[str]
            Filter by camera make

        model : typing.Optional[str]
            Filter by camera model

        state : typing.Optional[str]
            Filter by state/province

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[str]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "search/suggestions",
            method="GET",
            params={
                "country": country,
                "includeNull": include_null,
                "lensModel": lens_model,
                "make": make,
                "model": model,
                "state": state,
                "type": type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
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
