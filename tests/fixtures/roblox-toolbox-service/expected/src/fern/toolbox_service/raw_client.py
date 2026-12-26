

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..types.bad_request_error_body import BadRequestErrorBody
from ..types.creator_store_asset import CreatorStoreAsset
from ..types.forbidden_error_body import ForbiddenErrorBody
from ..types.model_instance_type import ModelInstanceType
from ..types.model_sub_type import ModelSubType
from ..types.music_chart_type import MusicChartType
from ..types.not_found_error_body import NotFoundErrorBody
from ..types.search_audio_type_model import SearchAudioTypeModel
from ..types.search_category_type import SearchCategoryType
from ..types.search_creator_store_assets_response import SearchCreatorStoreAssetsResponse
from ..types.search_view import SearchView
from ..types.sort_category import SortCategory
from ..types.sort_direction import SortDirection
from ..types.too_many_requests_error_body import TooManyRequestsErrorBody
from pydantic import ValidationError


class RawToolboxServiceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def search_creator_store_assets(
        self,
        *,
        search_category_type: SearchCategoryType,
        query: typing.Optional[str] = None,
        model_sub_types: typing.Optional[typing.Sequence[ModelSubType]] = None,
        excluded_model_sub_types: typing.Optional[typing.Sequence[ModelSubType]] = None,
        creator: typing.Optional[str] = None,
        user_id: typing.Optional[int] = None,
        group_id: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        page_number: typing.Optional[int] = None,
        max_page_size: typing.Optional[int] = None,
        sort_direction: typing.Optional[SortDirection] = None,
        sort_category: typing.Optional[SortCategory] = None,
        audio_min_duration_seconds: typing.Optional[int] = None,
        audio_max_duration_seconds: typing.Optional[int] = None,
        audio_artist: typing.Optional[str] = None,
        audio_album: typing.Optional[str] = None,
        include_top_charts: typing.Optional[bool] = None,
        audio_types: typing.Optional[typing.Sequence[SearchAudioTypeModel]] = None,
        included_instance_types: typing.Optional[typing.Sequence[ModelInstanceType]] = None,
        include_only_verified_creators: typing.Optional[bool] = None,
        min_price_cents: typing.Optional[int] = None,
        max_price_cents: typing.Optional[int] = None,
        facets: typing.Optional[typing.Sequence[str]] = None,
        category_path: typing.Optional[str] = None,
        search_view: typing.Optional[SearchView] = None,
        music_chart_type: typing.Optional[MusicChartType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Optional[SearchCreatorStoreAssetsResponse]]:
        """
        Search Creator Store for assets.

        Parameters
        ----------
        search_category_type : SearchCategoryType
            The asset type to search within.

        query : typing.Optional[str]
            The search terms used to filter the results.

        model_sub_types : typing.Optional[typing.Sequence[ModelSubType]]
            When searching for models, the subtypes associated with the search results.

        excluded_model_sub_types : typing.Optional[typing.Sequence[ModelSubType]]
            When searching for models, the subtypes not associated with the search results.

        creator : typing.Optional[str]
            Deprecated: Please refer to the 'userId' and 'groupId' properties instead. The creator type and ID. E.g. "user/123" or "group/456"

        user_id : typing.Optional[int]
            The User ID of the creator. Only one of 'userId' and 'groupId' can be present in a query.

        group_id : typing.Optional[int]
            The Group ID of the creator. Only one of 'userId' and 'groupId' can be present in a query.

        page_token : typing.Optional[str]
            The identifier for the desired search results page. Only one of 'pageNumber' and 'pageToken' can be present in a query.

        page_number : typing.Optional[int]
            The page number to retrieve, starting from 0. Only one of 'pageNumber' and 'pageToken' can be present in a query.

        max_page_size : typing.Optional[int]
            The number of assets to be returned. Cannot be larger than 100.

        sort_direction : typing.Optional[SortDirection]
            The sort direction of the search results.

        sort_category : typing.Optional[SortCategory]
            The category to sort the search results by.

        audio_min_duration_seconds : typing.Optional[int]
            When searching for audio, the minimum duration of the audio assets. If included, must be greater than or equal to 0.

        audio_max_duration_seconds : typing.Optional[int]
            When searching for audio, the maximum duration of the audio assets. If included, must be greater than or equal to 0.

        audio_artist : typing.Optional[str]
            When searching for audio, the artist name of the audio assets.

        audio_album : typing.Optional[str]
            When searching for audio, the album name of the audio assets.

        include_top_charts : typing.Optional[bool]

        audio_types : typing.Optional[typing.Sequence[SearchAudioTypeModel]]
            When searching for audio, the type of the audio assets.

        included_instance_types : typing.Optional[typing.Sequence[ModelInstanceType]]
            When searching for models, this filters that the following [Instance](https://create.roblox.com/docs/reference/engine/classes/Instance) types are included in the model.

        include_only_verified_creators : typing.Optional[bool]
            Whether the results should only include assets created by verified creators.

        min_price_cents : typing.Optional[int]
            The minimum price of the asset in cents. If included, must be greater than or equal to 0.

        max_price_cents : typing.Optional[int]
            The maximum price of the asset in cents. If included, must be greater than or equal to 0.

        facets : typing.Optional[typing.Sequence[str]]
            Additional keywords to query by.

        category_path : typing.Optional[str]

        search_view : typing.Optional[SearchView]
            Indicates which fields will be populated in the response.

        music_chart_type : typing.Optional[MusicChartType]
            Indicates which music charts to filter from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Optional[SearchCreatorStoreAssetsResponse]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "toolbox-service/v2/assets:search",
            method="GET",
            params={
                "searchCategoryType": search_category_type,
                "query": query,
                "modelSubTypes": model_sub_types,
                "excludedModelSubTypes": excluded_model_sub_types,
                "creator": creator,
                "userId": user_id,
                "groupId": group_id,
                "pageToken": page_token,
                "pageNumber": page_number,
                "maxPageSize": max_page_size,
                "sortDirection": sort_direction,
                "sortCategory": sort_category,
                "audioMinDurationSeconds": audio_min_duration_seconds,
                "audioMaxDurationSeconds": audio_max_duration_seconds,
                "audioArtist": audio_artist,
                "audioAlbum": audio_album,
                "includeTopCharts": include_top_charts,
                "audioTypes": audio_types,
                "includedInstanceTypes": included_instance_types,
                "includeOnlyVerifiedCreators": include_only_verified_creators,
                "minPriceCents": min_price_cents,
                "maxPriceCents": max_price_cents,
                "facets": facets,
                "categoryPath": category_path,
                "searchView": search_view,
                "musicChartType": music_chart_type,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[SearchCreatorStoreAssetsResponse],
                    parse_obj_as(
                        type_=typing.Optional[SearchCreatorStoreAssetsResponse],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Optional[BadRequestErrorBody],
                        parse_obj_as(
                            type_=typing.Optional[BadRequestErrorBody],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Optional[TooManyRequestsErrorBody],
                        parse_obj_as(
                            type_=typing.Optional[TooManyRequestsErrorBody],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_creator_store_asset_details(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Optional[CreatorStoreAsset]]:
        """
        Get details for a single Creator Store asset.

        Parameters
        ----------
        id : int
            The asset ID to retrieve details for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Optional[CreatorStoreAsset]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"toolbox-service/v2/assets/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[CreatorStoreAsset],
                    parse_obj_as(
                        type_=typing.Optional[CreatorStoreAsset],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Optional[ForbiddenErrorBody],
                        parse_obj_as(
                            type_=typing.Optional[ForbiddenErrorBody],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Optional[NotFoundErrorBody],
                        parse_obj_as(
                            type_=typing.Optional[NotFoundErrorBody],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Optional[TooManyRequestsErrorBody],
                        parse_obj_as(
                            type_=typing.Optional[TooManyRequestsErrorBody],
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawToolboxServiceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def search_creator_store_assets(
        self,
        *,
        search_category_type: SearchCategoryType,
        query: typing.Optional[str] = None,
        model_sub_types: typing.Optional[typing.Sequence[ModelSubType]] = None,
        excluded_model_sub_types: typing.Optional[typing.Sequence[ModelSubType]] = None,
        creator: typing.Optional[str] = None,
        user_id: typing.Optional[int] = None,
        group_id: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        page_number: typing.Optional[int] = None,
        max_page_size: typing.Optional[int] = None,
        sort_direction: typing.Optional[SortDirection] = None,
        sort_category: typing.Optional[SortCategory] = None,
        audio_min_duration_seconds: typing.Optional[int] = None,
        audio_max_duration_seconds: typing.Optional[int] = None,
        audio_artist: typing.Optional[str] = None,
        audio_album: typing.Optional[str] = None,
        include_top_charts: typing.Optional[bool] = None,
        audio_types: typing.Optional[typing.Sequence[SearchAudioTypeModel]] = None,
        included_instance_types: typing.Optional[typing.Sequence[ModelInstanceType]] = None,
        include_only_verified_creators: typing.Optional[bool] = None,
        min_price_cents: typing.Optional[int] = None,
        max_price_cents: typing.Optional[int] = None,
        facets: typing.Optional[typing.Sequence[str]] = None,
        category_path: typing.Optional[str] = None,
        search_view: typing.Optional[SearchView] = None,
        music_chart_type: typing.Optional[MusicChartType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Optional[SearchCreatorStoreAssetsResponse]]:
        """
        Search Creator Store for assets.

        Parameters
        ----------
        search_category_type : SearchCategoryType
            The asset type to search within.

        query : typing.Optional[str]
            The search terms used to filter the results.

        model_sub_types : typing.Optional[typing.Sequence[ModelSubType]]
            When searching for models, the subtypes associated with the search results.

        excluded_model_sub_types : typing.Optional[typing.Sequence[ModelSubType]]
            When searching for models, the subtypes not associated with the search results.

        creator : typing.Optional[str]
            Deprecated: Please refer to the 'userId' and 'groupId' properties instead. The creator type and ID. E.g. "user/123" or "group/456"

        user_id : typing.Optional[int]
            The User ID of the creator. Only one of 'userId' and 'groupId' can be present in a query.

        group_id : typing.Optional[int]
            The Group ID of the creator. Only one of 'userId' and 'groupId' can be present in a query.

        page_token : typing.Optional[str]
            The identifier for the desired search results page. Only one of 'pageNumber' and 'pageToken' can be present in a query.

        page_number : typing.Optional[int]
            The page number to retrieve, starting from 0. Only one of 'pageNumber' and 'pageToken' can be present in a query.

        max_page_size : typing.Optional[int]
            The number of assets to be returned. Cannot be larger than 100.

        sort_direction : typing.Optional[SortDirection]
            The sort direction of the search results.

        sort_category : typing.Optional[SortCategory]
            The category to sort the search results by.

        audio_min_duration_seconds : typing.Optional[int]
            When searching for audio, the minimum duration of the audio assets. If included, must be greater than or equal to 0.

        audio_max_duration_seconds : typing.Optional[int]
            When searching for audio, the maximum duration of the audio assets. If included, must be greater than or equal to 0.

        audio_artist : typing.Optional[str]
            When searching for audio, the artist name of the audio assets.

        audio_album : typing.Optional[str]
            When searching for audio, the album name of the audio assets.

        include_top_charts : typing.Optional[bool]

        audio_types : typing.Optional[typing.Sequence[SearchAudioTypeModel]]
            When searching for audio, the type of the audio assets.

        included_instance_types : typing.Optional[typing.Sequence[ModelInstanceType]]
            When searching for models, this filters that the following [Instance](https://create.roblox.com/docs/reference/engine/classes/Instance) types are included in the model.

        include_only_verified_creators : typing.Optional[bool]
            Whether the results should only include assets created by verified creators.

        min_price_cents : typing.Optional[int]
            The minimum price of the asset in cents. If included, must be greater than or equal to 0.

        max_price_cents : typing.Optional[int]
            The maximum price of the asset in cents. If included, must be greater than or equal to 0.

        facets : typing.Optional[typing.Sequence[str]]
            Additional keywords to query by.

        category_path : typing.Optional[str]

        search_view : typing.Optional[SearchView]
            Indicates which fields will be populated in the response.

        music_chart_type : typing.Optional[MusicChartType]
            Indicates which music charts to filter from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Optional[SearchCreatorStoreAssetsResponse]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "toolbox-service/v2/assets:search",
            method="GET",
            params={
                "searchCategoryType": search_category_type,
                "query": query,
                "modelSubTypes": model_sub_types,
                "excludedModelSubTypes": excluded_model_sub_types,
                "creator": creator,
                "userId": user_id,
                "groupId": group_id,
                "pageToken": page_token,
                "pageNumber": page_number,
                "maxPageSize": max_page_size,
                "sortDirection": sort_direction,
                "sortCategory": sort_category,
                "audioMinDurationSeconds": audio_min_duration_seconds,
                "audioMaxDurationSeconds": audio_max_duration_seconds,
                "audioArtist": audio_artist,
                "audioAlbum": audio_album,
                "includeTopCharts": include_top_charts,
                "audioTypes": audio_types,
                "includedInstanceTypes": included_instance_types,
                "includeOnlyVerifiedCreators": include_only_verified_creators,
                "minPriceCents": min_price_cents,
                "maxPriceCents": max_price_cents,
                "facets": facets,
                "categoryPath": category_path,
                "searchView": search_view,
                "musicChartType": music_chart_type,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[SearchCreatorStoreAssetsResponse],
                    parse_obj_as(
                        type_=typing.Optional[SearchCreatorStoreAssetsResponse],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Optional[BadRequestErrorBody],
                        parse_obj_as(
                            type_=typing.Optional[BadRequestErrorBody],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Optional[TooManyRequestsErrorBody],
                        parse_obj_as(
                            type_=typing.Optional[TooManyRequestsErrorBody],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_creator_store_asset_details(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Optional[CreatorStoreAsset]]:
        """
        Get details for a single Creator Store asset.

        Parameters
        ----------
        id : int
            The asset ID to retrieve details for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Optional[CreatorStoreAsset]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"toolbox-service/v2/assets/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[CreatorStoreAsset],
                    parse_obj_as(
                        type_=typing.Optional[CreatorStoreAsset],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Optional[ForbiddenErrorBody],
                        parse_obj_as(
                            type_=typing.Optional[ForbiddenErrorBody],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Optional[NotFoundErrorBody],
                        parse_obj_as(
                            type_=typing.Optional[NotFoundErrorBody],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Optional[TooManyRequestsErrorBody],
                        parse_obj_as(
                            type_=typing.Optional[TooManyRequestsErrorBody],
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
