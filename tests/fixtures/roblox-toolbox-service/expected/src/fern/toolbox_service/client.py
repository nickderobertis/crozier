

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.creator_store_asset import CreatorStoreAsset
from ..types.model_instance_type import ModelInstanceType
from ..types.model_sub_type import ModelSubType
from ..types.music_chart_type import MusicChartType
from ..types.search_audio_type_model import SearchAudioTypeModel
from ..types.search_category_type import SearchCategoryType
from ..types.search_creator_store_assets_response import SearchCreatorStoreAssetsResponse
from ..types.search_view import SearchView
from ..types.sort_category import SortCategory
from ..types.sort_direction import SortDirection
from .raw_client import AsyncRawToolboxServiceClient, RawToolboxServiceClient


class ToolboxServiceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawToolboxServiceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawToolboxServiceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawToolboxServiceClient
        """
        return self._raw_client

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
    ) -> typing.Optional[SearchCreatorStoreAssetsResponse]:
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
        typing.Optional[SearchCreatorStoreAssetsResponse]
            Success

        Examples
        --------
        from fern import FernApi, SearchCategoryType

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.toolbox_service.search_creator_store_assets(
            search_category_type=SearchCategoryType.AUDIO,
        )
        """
        _response = self._raw_client.search_creator_store_assets(
            search_category_type=search_category_type,
            query=query,
            model_sub_types=model_sub_types,
            excluded_model_sub_types=excluded_model_sub_types,
            creator=creator,
            user_id=user_id,
            group_id=group_id,
            page_token=page_token,
            page_number=page_number,
            max_page_size=max_page_size,
            sort_direction=sort_direction,
            sort_category=sort_category,
            audio_min_duration_seconds=audio_min_duration_seconds,
            audio_max_duration_seconds=audio_max_duration_seconds,
            audio_artist=audio_artist,
            audio_album=audio_album,
            include_top_charts=include_top_charts,
            audio_types=audio_types,
            included_instance_types=included_instance_types,
            include_only_verified_creators=include_only_verified_creators,
            min_price_cents=min_price_cents,
            max_price_cents=max_price_cents,
            facets=facets,
            category_path=category_path,
            search_view=search_view,
            music_chart_type=music_chart_type,
            request_options=request_options,
        )
        return _response.data

    def get_creator_store_asset_details(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[CreatorStoreAsset]:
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
        typing.Optional[CreatorStoreAsset]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.toolbox_service.get_creator_store_asset_details(
            id=1000000,
        )
        """
        _response = self._raw_client.get_creator_store_asset_details(id, request_options=request_options)
        return _response.data


class AsyncToolboxServiceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawToolboxServiceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawToolboxServiceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawToolboxServiceClient
        """
        return self._raw_client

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
    ) -> typing.Optional[SearchCreatorStoreAssetsResponse]:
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
        typing.Optional[SearchCreatorStoreAssetsResponse]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SearchCategoryType

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.toolbox_service.search_creator_store_assets(
                search_category_type=SearchCategoryType.AUDIO,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_creator_store_assets(
            search_category_type=search_category_type,
            query=query,
            model_sub_types=model_sub_types,
            excluded_model_sub_types=excluded_model_sub_types,
            creator=creator,
            user_id=user_id,
            group_id=group_id,
            page_token=page_token,
            page_number=page_number,
            max_page_size=max_page_size,
            sort_direction=sort_direction,
            sort_category=sort_category,
            audio_min_duration_seconds=audio_min_duration_seconds,
            audio_max_duration_seconds=audio_max_duration_seconds,
            audio_artist=audio_artist,
            audio_album=audio_album,
            include_top_charts=include_top_charts,
            audio_types=audio_types,
            included_instance_types=included_instance_types,
            include_only_verified_creators=include_only_verified_creators,
            min_price_cents=min_price_cents,
            max_price_cents=max_price_cents,
            facets=facets,
            category_path=category_path,
            search_view=search_view,
            music_chart_type=music_chart_type,
            request_options=request_options,
        )
        return _response.data

    async def get_creator_store_asset_details(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[CreatorStoreAsset]:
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
        typing.Optional[CreatorStoreAsset]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.toolbox_service.get_creator_store_asset_details(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_creator_store_asset_details(id, request_options=request_options)
        return _response.data
