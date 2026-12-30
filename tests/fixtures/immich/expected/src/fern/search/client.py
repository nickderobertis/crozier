

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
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
from .raw_client import AsyncRawSearchClient, RawSearchClient


OMIT = typing.cast(typing.Any, ...)


class SearchClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSearchClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSearchClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSearchClient
        """
        return self._raw_client

    def get_assets_by_city(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetResponseDto]:
        """
        Retrieve a list of assets with each asset belonging to a different city. This endpoint is used on the places pages to show a single thumbnail for each city the user has assets in.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.search.get_assets_by_city()
        """
        _response = self._raw_client.get_assets_by_city(request_options=request_options)
        return _response.data

    def get_explore_data(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SearchExploreResponseDto]:
        """
        Retrieve data for the explore section, such as popular people and places.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SearchExploreResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.search.get_explore_data()
        """
        _response = self._raw_client.get_explore_data(request_options=request_options)
        return _response.data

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
    ) -> typing.List[AssetResponseDto]:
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
        typing.List[AssetResponseDto]


        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.search.large_assets(
            created_after=datetime.datetime.fromisoformat(
                "2024-01-01 00:00:00+00:00",
            ),
            created_before=datetime.datetime.fromisoformat(
                "2024-01-01 00:00:00+00:00",
            ),
            taken_after=datetime.datetime.fromisoformat(
                "2024-01-01 00:00:00+00:00",
            ),
            taken_before=datetime.datetime.fromisoformat(
                "2024-01-01 00:00:00+00:00",
            ),
            trashed_after=datetime.datetime.fromisoformat(
                "2024-01-01 00:00:00+00:00",
            ),
            trashed_before=datetime.datetime.fromisoformat(
                "2024-01-01 00:00:00+00:00",
            ),
            updated_after=datetime.datetime.fromisoformat(
                "2024-01-01 00:00:00+00:00",
            ),
            updated_before=datetime.datetime.fromisoformat(
                "2024-01-01 00:00:00+00:00",
            ),
        )
        """
        _response = self._raw_client.large_assets(
            album_ids=album_ids,
            city=city,
            country=country,
            created_after=created_after,
            created_before=created_before,
            is_encoded=is_encoded,
            is_favorite=is_favorite,
            is_motion=is_motion,
            is_not_in_album=is_not_in_album,
            is_offline=is_offline,
            lens_model=lens_model,
            library_id=library_id,
            make=make,
            min_file_size=min_file_size,
            model=model,
            ocr=ocr,
            person_ids=person_ids,
            rating=rating,
            size=size,
            state=state,
            tag_ids=tag_ids,
            taken_after=taken_after,
            taken_before=taken_before,
            trashed_after=trashed_after,
            trashed_before=trashed_before,
            type=type,
            updated_after=updated_after,
            updated_before=updated_before,
            visibility=visibility,
            with_deleted=with_deleted,
            with_exif=with_exif,
            request_options=request_options,
        )
        return _response.data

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
    ) -> SearchResponseDto:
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
        SearchResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.search.assets()
        """
        _response = self._raw_client.assets(
            key=key,
            slug=slug,
            album_ids=album_ids,
            checksum=checksum,
            city=city,
            country=country,
            created_after=created_after,
            created_before=created_before,
            cursor=cursor,
            description=description,
            encoded_video_path=encoded_video_path,
            filter=filter,
            id=id,
            is_encoded=is_encoded,
            is_favorite=is_favorite,
            is_motion=is_motion,
            is_not_in_album=is_not_in_album,
            is_offline=is_offline,
            lens_model=lens_model,
            library_id=library_id,
            make=make,
            model=model,
            ocr=ocr,
            order=order,
            order_by=order_by,
            original_file_name=original_file_name,
            original_path=original_path,
            page=page,
            person_ids=person_ids,
            preview_path=preview_path,
            rating=rating,
            size=size,
            state=state,
            tag_ids=tag_ids,
            taken_after=taken_after,
            taken_before=taken_before,
            thumbnail_path=thumbnail_path,
            trashed_after=trashed_after,
            trashed_before=trashed_before,
            type=type,
            updated_after=updated_after,
            updated_before=updated_before,
            visibility=visibility,
            with_deleted=with_deleted,
            with_exif=with_exif,
            with_people=with_people,
            with_stacked=with_stacked,
            request_options=request_options,
        )
        return _response.data

    def person(
        self,
        *,
        name: str,
        with_hidden: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PersonResponseDto]:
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
        typing.List[PersonResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.search.person(
            name="name",
        )
        """
        _response = self._raw_client.person(name=name, with_hidden=with_hidden, request_options=request_options)
        return _response.data

    def places(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PlacesResponseDto]:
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
        typing.List[PlacesResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.search.places(
            name="name",
        )
        """
        _response = self._raw_client.places(name=name, request_options=request_options)
        return _response.data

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
    ) -> typing.List[AssetResponseDto]:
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
        typing.List[AssetResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.search.random()
        """
        _response = self._raw_client.random(
            album_ids=album_ids,
            city=city,
            country=country,
            created_after=created_after,
            created_before=created_before,
            filter=filter,
            is_encoded=is_encoded,
            is_favorite=is_favorite,
            is_motion=is_motion,
            is_not_in_album=is_not_in_album,
            is_offline=is_offline,
            lens_model=lens_model,
            library_id=library_id,
            make=make,
            model=model,
            ocr=ocr,
            person_ids=person_ids,
            rating=rating,
            size=size,
            state=state,
            tag_ids=tag_ids,
            taken_after=taken_after,
            taken_before=taken_before,
            trashed_after=trashed_after,
            trashed_before=trashed_before,
            type=type,
            updated_after=updated_after,
            updated_before=updated_before,
            visibility=visibility,
            with_deleted=with_deleted,
            with_exif=with_exif,
            with_people=with_people,
            with_stacked=with_stacked,
            request_options=request_options,
        )
        return _response.data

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
    ) -> SearchResponseDto:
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
        SearchResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.search.smart()
        """
        _response = self._raw_client.smart(
            album_ids=album_ids,
            city=city,
            country=country,
            created_after=created_after,
            created_before=created_before,
            filter=filter,
            is_encoded=is_encoded,
            is_favorite=is_favorite,
            is_motion=is_motion,
            is_not_in_album=is_not_in_album,
            is_offline=is_offline,
            language=language,
            lens_model=lens_model,
            library_id=library_id,
            make=make,
            model=model,
            ocr=ocr,
            page=page,
            person_ids=person_ids,
            query=query,
            query_asset_id=query_asset_id,
            rating=rating,
            size=size,
            state=state,
            tag_ids=tag_ids,
            taken_after=taken_after,
            taken_before=taken_before,
            trashed_after=trashed_after,
            trashed_before=trashed_before,
            type=type,
            updated_after=updated_after,
            updated_before=updated_before,
            visibility=visibility,
            with_deleted=with_deleted,
            with_exif=with_exif,
            request_options=request_options,
        )
        return _response.data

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
    ) -> SearchStatisticsResponseDto:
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
        SearchStatisticsResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.search.asset_statistics()
        """
        _response = self._raw_client.asset_statistics(
            album_ids=album_ids,
            city=city,
            country=country,
            created_after=created_after,
            created_before=created_before,
            description=description,
            filter=filter,
            is_encoded=is_encoded,
            is_favorite=is_favorite,
            is_motion=is_motion,
            is_not_in_album=is_not_in_album,
            is_offline=is_offline,
            lens_model=lens_model,
            library_id=library_id,
            make=make,
            model=model,
            ocr=ocr,
            person_ids=person_ids,
            rating=rating,
            state=state,
            tag_ids=tag_ids,
            taken_after=taken_after,
            taken_before=taken_before,
            trashed_after=trashed_after,
            trashed_before=trashed_before,
            type=type,
            updated_after=updated_after,
            updated_before=updated_before,
            visibility=visibility,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[str]:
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
        typing.List[str]


        Examples
        --------
        from fern import FernApi, SearchSuggestionType

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.search.get_search_suggestions(
            type=SearchSuggestionType.COUNTRY,
        )
        """
        _response = self._raw_client.get_search_suggestions(
            type=type,
            country=country,
            include_null=include_null,
            lens_model=lens_model,
            make=make,
            model=model,
            state=state,
            request_options=request_options,
        )
        return _response.data


class AsyncSearchClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSearchClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSearchClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSearchClient
        """
        return self._raw_client

    async def get_assets_by_city(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetResponseDto]:
        """
        Retrieve a list of assets with each asset belonging to a different city. This endpoint is used on the places pages to show a single thumbnail for each city the user has assets in.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.get_assets_by_city()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_assets_by_city(request_options=request_options)
        return _response.data

    async def get_explore_data(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SearchExploreResponseDto]:
        """
        Retrieve data for the explore section, such as popular people and places.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SearchExploreResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.get_explore_data()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_explore_data(request_options=request_options)
        return _response.data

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
    ) -> typing.List[AssetResponseDto]:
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
        typing.List[AssetResponseDto]


        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.large_assets(
                created_after=datetime.datetime.fromisoformat(
                    "2024-01-01 00:00:00+00:00",
                ),
                created_before=datetime.datetime.fromisoformat(
                    "2024-01-01 00:00:00+00:00",
                ),
                taken_after=datetime.datetime.fromisoformat(
                    "2024-01-01 00:00:00+00:00",
                ),
                taken_before=datetime.datetime.fromisoformat(
                    "2024-01-01 00:00:00+00:00",
                ),
                trashed_after=datetime.datetime.fromisoformat(
                    "2024-01-01 00:00:00+00:00",
                ),
                trashed_before=datetime.datetime.fromisoformat(
                    "2024-01-01 00:00:00+00:00",
                ),
                updated_after=datetime.datetime.fromisoformat(
                    "2024-01-01 00:00:00+00:00",
                ),
                updated_before=datetime.datetime.fromisoformat(
                    "2024-01-01 00:00:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.large_assets(
            album_ids=album_ids,
            city=city,
            country=country,
            created_after=created_after,
            created_before=created_before,
            is_encoded=is_encoded,
            is_favorite=is_favorite,
            is_motion=is_motion,
            is_not_in_album=is_not_in_album,
            is_offline=is_offline,
            lens_model=lens_model,
            library_id=library_id,
            make=make,
            min_file_size=min_file_size,
            model=model,
            ocr=ocr,
            person_ids=person_ids,
            rating=rating,
            size=size,
            state=state,
            tag_ids=tag_ids,
            taken_after=taken_after,
            taken_before=taken_before,
            trashed_after=trashed_after,
            trashed_before=trashed_before,
            type=type,
            updated_after=updated_after,
            updated_before=updated_before,
            visibility=visibility,
            with_deleted=with_deleted,
            with_exif=with_exif,
            request_options=request_options,
        )
        return _response.data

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
    ) -> SearchResponseDto:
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
        SearchResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.assets()


        asyncio.run(main())
        """
        _response = await self._raw_client.assets(
            key=key,
            slug=slug,
            album_ids=album_ids,
            checksum=checksum,
            city=city,
            country=country,
            created_after=created_after,
            created_before=created_before,
            cursor=cursor,
            description=description,
            encoded_video_path=encoded_video_path,
            filter=filter,
            id=id,
            is_encoded=is_encoded,
            is_favorite=is_favorite,
            is_motion=is_motion,
            is_not_in_album=is_not_in_album,
            is_offline=is_offline,
            lens_model=lens_model,
            library_id=library_id,
            make=make,
            model=model,
            ocr=ocr,
            order=order,
            order_by=order_by,
            original_file_name=original_file_name,
            original_path=original_path,
            page=page,
            person_ids=person_ids,
            preview_path=preview_path,
            rating=rating,
            size=size,
            state=state,
            tag_ids=tag_ids,
            taken_after=taken_after,
            taken_before=taken_before,
            thumbnail_path=thumbnail_path,
            trashed_after=trashed_after,
            trashed_before=trashed_before,
            type=type,
            updated_after=updated_after,
            updated_before=updated_before,
            visibility=visibility,
            with_deleted=with_deleted,
            with_exif=with_exif,
            with_people=with_people,
            with_stacked=with_stacked,
            request_options=request_options,
        )
        return _response.data

    async def person(
        self,
        *,
        name: str,
        with_hidden: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PersonResponseDto]:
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
        typing.List[PersonResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.person(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.person(name=name, with_hidden=with_hidden, request_options=request_options)
        return _response.data

    async def places(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PlacesResponseDto]:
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
        typing.List[PlacesResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.places(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.places(name=name, request_options=request_options)
        return _response.data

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
    ) -> typing.List[AssetResponseDto]:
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
        typing.List[AssetResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.random()


        asyncio.run(main())
        """
        _response = await self._raw_client.random(
            album_ids=album_ids,
            city=city,
            country=country,
            created_after=created_after,
            created_before=created_before,
            filter=filter,
            is_encoded=is_encoded,
            is_favorite=is_favorite,
            is_motion=is_motion,
            is_not_in_album=is_not_in_album,
            is_offline=is_offline,
            lens_model=lens_model,
            library_id=library_id,
            make=make,
            model=model,
            ocr=ocr,
            person_ids=person_ids,
            rating=rating,
            size=size,
            state=state,
            tag_ids=tag_ids,
            taken_after=taken_after,
            taken_before=taken_before,
            trashed_after=trashed_after,
            trashed_before=trashed_before,
            type=type,
            updated_after=updated_after,
            updated_before=updated_before,
            visibility=visibility,
            with_deleted=with_deleted,
            with_exif=with_exif,
            with_people=with_people,
            with_stacked=with_stacked,
            request_options=request_options,
        )
        return _response.data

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
    ) -> SearchResponseDto:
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
        SearchResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.smart()


        asyncio.run(main())
        """
        _response = await self._raw_client.smart(
            album_ids=album_ids,
            city=city,
            country=country,
            created_after=created_after,
            created_before=created_before,
            filter=filter,
            is_encoded=is_encoded,
            is_favorite=is_favorite,
            is_motion=is_motion,
            is_not_in_album=is_not_in_album,
            is_offline=is_offline,
            language=language,
            lens_model=lens_model,
            library_id=library_id,
            make=make,
            model=model,
            ocr=ocr,
            page=page,
            person_ids=person_ids,
            query=query,
            query_asset_id=query_asset_id,
            rating=rating,
            size=size,
            state=state,
            tag_ids=tag_ids,
            taken_after=taken_after,
            taken_before=taken_before,
            trashed_after=trashed_after,
            trashed_before=trashed_before,
            type=type,
            updated_after=updated_after,
            updated_before=updated_before,
            visibility=visibility,
            with_deleted=with_deleted,
            with_exif=with_exif,
            request_options=request_options,
        )
        return _response.data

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
    ) -> SearchStatisticsResponseDto:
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
        SearchStatisticsResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.asset_statistics()


        asyncio.run(main())
        """
        _response = await self._raw_client.asset_statistics(
            album_ids=album_ids,
            city=city,
            country=country,
            created_after=created_after,
            created_before=created_before,
            description=description,
            filter=filter,
            is_encoded=is_encoded,
            is_favorite=is_favorite,
            is_motion=is_motion,
            is_not_in_album=is_not_in_album,
            is_offline=is_offline,
            lens_model=lens_model,
            library_id=library_id,
            make=make,
            model=model,
            ocr=ocr,
            person_ids=person_ids,
            rating=rating,
            state=state,
            tag_ids=tag_ids,
            taken_after=taken_after,
            taken_before=taken_before,
            trashed_after=trashed_after,
            trashed_before=trashed_before,
            type=type,
            updated_after=updated_after,
            updated_before=updated_before,
            visibility=visibility,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[str]:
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
        typing.List[str]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SearchSuggestionType

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.get_search_suggestions(
                type=SearchSuggestionType.COUNTRY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_search_suggestions(
            type=type,
            country=country,
            include_null=include_null,
            lens_model=lens_model,
            make=make,
            model=model,
            state=state,
            request_options=request_options,
        )
        return _response.data
