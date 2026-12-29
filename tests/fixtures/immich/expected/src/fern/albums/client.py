

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.album_response_dto import AlbumResponseDto
from ..types.album_statistics_response_dto import AlbumStatisticsResponseDto
from ..types.album_user_add_dto import AlbumUserAddDto
from ..types.album_user_create_dto import AlbumUserCreateDto
from ..types.album_user_role import AlbumUserRole
from ..types.albums_add_assets_response_dto import AlbumsAddAssetsResponseDto
from ..types.asset_order import AssetOrder
from ..types.bulk_id_response_dto import BulkIdResponseDto
from ..types.map_marker_response_dto import MapMarkerResponseDto
from .raw_client import AsyncRawAlbumsClient, RawAlbumsClient


OMIT = typing.cast(typing.Any, ...)


class AlbumsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAlbumsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAlbumsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAlbumsClient
        """
        return self._raw_client

    def get_all_albums(
        self,
        *,
        asset_id: typing.Optional[str] = None,
        id: typing.Optional[str] = None,
        is_owned: typing.Optional[bool] = None,
        is_shared: typing.Optional[bool] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AlbumResponseDto]:
        """
        Retrieve a list of albums available to the authenticated user.

        Parameters
        ----------
        asset_id : typing.Optional[str]
            Filter albums containing this asset ID (ignores other parameters)

        id : typing.Optional[str]
            Album ID

        is_owned : typing.Optional[bool]
            Filter by ownership: true = only owned, false = only shared-with-me, undefined = no filter

        is_shared : typing.Optional[bool]
            Filter by shared status: true = only shared, false = not shared, undefined = no filter

        name : typing.Optional[str]
            Album name (exact match)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AlbumResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.albums.get_all_albums()
        """
        _response = self._raw_client.get_all_albums(
            asset_id=asset_id, id=id, is_owned=is_owned, is_shared=is_shared, name=name, request_options=request_options
        )
        return _response.data

    def create_album(
        self,
        *,
        album_name: str,
        album_users: typing.Optional[typing.Sequence[AlbumUserCreateDto]] = OMIT,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumResponseDto:
        """
        Create a new album. The album can also be created with initial users and assets.

        Parameters
        ----------
        album_name : str
            Album name

        album_users : typing.Optional[typing.Sequence[AlbumUserCreateDto]]
            Album users

        asset_ids : typing.Optional[typing.Sequence[str]]
            Initial asset IDs

        description : typing.Optional[str]
            Album description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.albums.create_album(
            album_name="albumName",
        )
        """
        _response = self._raw_client.create_album(
            album_name=album_name,
            album_users=album_users,
            asset_ids=asset_ids,
            description=description,
            request_options=request_options,
        )
        return _response.data

    def add_assets_to_albums(
        self,
        *,
        album_ids: typing.Sequence[str],
        asset_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumsAddAssetsResponseDto:
        """
        Send a list of asset IDs and album IDs to add each asset to each album.

        Parameters
        ----------
        album_ids : typing.Sequence[str]
            Album IDs

        asset_ids : typing.Sequence[str]
            Asset IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumsAddAssetsResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.albums.add_assets_to_albums(
            album_ids=["albumIds"],
            asset_ids=["assetIds"],
        )
        """
        _response = self._raw_client.add_assets_to_albums(
            album_ids=album_ids, asset_ids=asset_ids, request_options=request_options
        )
        return _response.data

    def get_album_statistics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AlbumStatisticsResponseDto:
        """
        Returns statistics about the albums available to the authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumStatisticsResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.albums.get_album_statistics()
        """
        _response = self._raw_client.get_album_statistics(request_options=request_options)
        return _response.data

    def get_album_info(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumResponseDto:
        """
        Retrieve information about a specific album by its ID.

        Parameters
        ----------
        id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.albums.get_album_info(
            id="id",
        )
        """
        _response = self._raw_client.get_album_info(id, key=key, slug=slug, request_options=request_options)
        return _response.data

    def delete_album(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific album by its ID. Note the album is initially trashed and then immediately scheduled for deletion, but relies on a background job to complete the process.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.albums.delete_album(
            id="id",
        )
        """
        _response = self._raw_client.delete_album(id, request_options=request_options)
        return _response.data

    def update_album_info(
        self,
        id: str,
        *,
        album_name: typing.Optional[str] = OMIT,
        album_thumbnail_asset_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        is_activity_enabled: typing.Optional[bool] = OMIT,
        order: typing.Optional[AssetOrder] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumResponseDto:
        """
        Update the information of a specific album by its ID. This endpoint can be used to update the album name, description, sort order, etc. However, it is not used to add or remove assets or users from the album.

        Parameters
        ----------
        id : str

        album_name : typing.Optional[str]
            Album name

        album_thumbnail_asset_id : typing.Optional[str]
            Album thumbnail asset ID

        description : typing.Optional[str]
            Album description

        is_activity_enabled : typing.Optional[bool]
            Enable activity feed

        order : typing.Optional[AssetOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.albums.update_album_info(
            id="id",
        )
        """
        _response = self._raw_client.update_album_info(
            id,
            album_name=album_name,
            album_thumbnail_asset_id=album_thumbnail_asset_id,
            description=description,
            is_activity_enabled=is_activity_enabled,
            order=order,
            request_options=request_options,
        )
        return _response.data

    def add_assets_to_album(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Add multiple assets to a specific album by its ID.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.albums.add_assets_to_album(
            id="id",
            ids=["ids"],
        )
        """
        _response = self._raw_client.add_assets_to_album(id, ids=ids, request_options=request_options)
        return _response.data

    def remove_asset_from_album(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Remove multiple assets from a specific album by its ID.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.albums.remove_asset_from_album(
            id="id",
            ids=["ids"],
        )
        """
        _response = self._raw_client.remove_asset_from_album(id, ids=ids, request_options=request_options)
        return _response.data

    def get_album_map_markers(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[MapMarkerResponseDto]:
        """
        Retrieve map marker information for a specific album by its ID.

        Parameters
        ----------
        id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MapMarkerResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.albums.get_album_map_markers(
            id="id",
        )
        """
        _response = self._raw_client.get_album_map_markers(id, key=key, slug=slug, request_options=request_options)
        return _response.data

    def update_album_user(
        self, id: str, user_id: str, *, role: AlbumUserRole, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Change the role for a specific user in a specific album.

        Parameters
        ----------
        id : str
            Album ID

        user_id : str
            Album user ID, or "me" to reference the current user.

        role : AlbumUserRole

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import AlbumUserRole, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.albums.update_album_user(
            id="id",
            user_id="userId",
            role=AlbumUserRole.EDITOR,
        )
        """
        _response = self._raw_client.update_album_user(id, user_id, role=role, request_options=request_options)
        return _response.data

    def remove_user_from_album(
        self, id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Remove a user from an album. Use an ID of "me" to leave a shared album.

        Parameters
        ----------
        id : str
            Album ID

        user_id : str
            Album user ID, or "me" to reference the current user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.albums.remove_user_from_album(
            id="id",
            user_id="userId",
        )
        """
        _response = self._raw_client.remove_user_from_album(id, user_id, request_options=request_options)
        return _response.data

    def add_users_to_album(
        self,
        id: str,
        *,
        album_users: typing.Sequence[AlbumUserAddDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumResponseDto:
        """
        Share an album with multiple users. Each user can be given a specific role in the album.

        Parameters
        ----------
        id : str

        album_users : typing.Sequence[AlbumUserAddDto]
            Album users to add

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumResponseDto


        Examples
        --------
        from fern import AlbumUserAddDto, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.albums.add_users_to_album(
            id="id",
            album_users=[
                AlbumUserAddDto(
                    user_id="userId",
                )
            ],
        )
        """
        _response = self._raw_client.add_users_to_album(id, album_users=album_users, request_options=request_options)
        return _response.data


class AsyncAlbumsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAlbumsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAlbumsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAlbumsClient
        """
        return self._raw_client

    async def get_all_albums(
        self,
        *,
        asset_id: typing.Optional[str] = None,
        id: typing.Optional[str] = None,
        is_owned: typing.Optional[bool] = None,
        is_shared: typing.Optional[bool] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AlbumResponseDto]:
        """
        Retrieve a list of albums available to the authenticated user.

        Parameters
        ----------
        asset_id : typing.Optional[str]
            Filter albums containing this asset ID (ignores other parameters)

        id : typing.Optional[str]
            Album ID

        is_owned : typing.Optional[bool]
            Filter by ownership: true = only owned, false = only shared-with-me, undefined = no filter

        is_shared : typing.Optional[bool]
            Filter by shared status: true = only shared, false = not shared, undefined = no filter

        name : typing.Optional[str]
            Album name (exact match)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AlbumResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.albums.get_all_albums()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_albums(
            asset_id=asset_id, id=id, is_owned=is_owned, is_shared=is_shared, name=name, request_options=request_options
        )
        return _response.data

    async def create_album(
        self,
        *,
        album_name: str,
        album_users: typing.Optional[typing.Sequence[AlbumUserCreateDto]] = OMIT,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumResponseDto:
        """
        Create a new album. The album can also be created with initial users and assets.

        Parameters
        ----------
        album_name : str
            Album name

        album_users : typing.Optional[typing.Sequence[AlbumUserCreateDto]]
            Album users

        asset_ids : typing.Optional[typing.Sequence[str]]
            Initial asset IDs

        description : typing.Optional[str]
            Album description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.albums.create_album(
                album_name="albumName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_album(
            album_name=album_name,
            album_users=album_users,
            asset_ids=asset_ids,
            description=description,
            request_options=request_options,
        )
        return _response.data

    async def add_assets_to_albums(
        self,
        *,
        album_ids: typing.Sequence[str],
        asset_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumsAddAssetsResponseDto:
        """
        Send a list of asset IDs and album IDs to add each asset to each album.

        Parameters
        ----------
        album_ids : typing.Sequence[str]
            Album IDs

        asset_ids : typing.Sequence[str]
            Asset IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumsAddAssetsResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.albums.add_assets_to_albums(
                album_ids=["albumIds"],
                asset_ids=["assetIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_assets_to_albums(
            album_ids=album_ids, asset_ids=asset_ids, request_options=request_options
        )
        return _response.data

    async def get_album_statistics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AlbumStatisticsResponseDto:
        """
        Returns statistics about the albums available to the authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumStatisticsResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.albums.get_album_statistics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_album_statistics(request_options=request_options)
        return _response.data

    async def get_album_info(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumResponseDto:
        """
        Retrieve information about a specific album by its ID.

        Parameters
        ----------
        id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.albums.get_album_info(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_album_info(id, key=key, slug=slug, request_options=request_options)
        return _response.data

    async def delete_album(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific album by its ID. Note the album is initially trashed and then immediately scheduled for deletion, but relies on a background job to complete the process.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.albums.delete_album(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_album(id, request_options=request_options)
        return _response.data

    async def update_album_info(
        self,
        id: str,
        *,
        album_name: typing.Optional[str] = OMIT,
        album_thumbnail_asset_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        is_activity_enabled: typing.Optional[bool] = OMIT,
        order: typing.Optional[AssetOrder] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumResponseDto:
        """
        Update the information of a specific album by its ID. This endpoint can be used to update the album name, description, sort order, etc. However, it is not used to add or remove assets or users from the album.

        Parameters
        ----------
        id : str

        album_name : typing.Optional[str]
            Album name

        album_thumbnail_asset_id : typing.Optional[str]
            Album thumbnail asset ID

        description : typing.Optional[str]
            Album description

        is_activity_enabled : typing.Optional[bool]
            Enable activity feed

        order : typing.Optional[AssetOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.albums.update_album_info(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_album_info(
            id,
            album_name=album_name,
            album_thumbnail_asset_id=album_thumbnail_asset_id,
            description=description,
            is_activity_enabled=is_activity_enabled,
            order=order,
            request_options=request_options,
        )
        return _response.data

    async def add_assets_to_album(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Add multiple assets to a specific album by its ID.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.albums.add_assets_to_album(
                id="id",
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_assets_to_album(id, ids=ids, request_options=request_options)
        return _response.data

    async def remove_asset_from_album(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Remove multiple assets from a specific album by its ID.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.albums.remove_asset_from_album(
                id="id",
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_asset_from_album(id, ids=ids, request_options=request_options)
        return _response.data

    async def get_album_map_markers(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[MapMarkerResponseDto]:
        """
        Retrieve map marker information for a specific album by its ID.

        Parameters
        ----------
        id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MapMarkerResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.albums.get_album_map_markers(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_album_map_markers(
            id, key=key, slug=slug, request_options=request_options
        )
        return _response.data

    async def update_album_user(
        self, id: str, user_id: str, *, role: AlbumUserRole, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Change the role for a specific user in a specific album.

        Parameters
        ----------
        id : str
            Album ID

        user_id : str
            Album user ID, or "me" to reference the current user.

        role : AlbumUserRole

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AlbumUserRole, AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.albums.update_album_user(
                id="id",
                user_id="userId",
                role=AlbumUserRole.EDITOR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_album_user(id, user_id, role=role, request_options=request_options)
        return _response.data

    async def remove_user_from_album(
        self, id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Remove a user from an album. Use an ID of "me" to leave a shared album.

        Parameters
        ----------
        id : str
            Album ID

        user_id : str
            Album user ID, or "me" to reference the current user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.albums.remove_user_from_album(
                id="id",
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_user_from_album(id, user_id, request_options=request_options)
        return _response.data

    async def add_users_to_album(
        self,
        id: str,
        *,
        album_users: typing.Sequence[AlbumUserAddDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumResponseDto:
        """
        Share an album with multiple users. Each user can be given a specific role in the album.

        Parameters
        ----------
        id : str

        album_users : typing.Sequence[AlbumUserAddDto]
            Album users to add

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumResponseDto


        Examples
        --------
        import asyncio

        from fern import AlbumUserAddDto, AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.albums.add_users_to_album(
                id="id",
                album_users=[
                    AlbumUserAddDto(
                        user_id="userId",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_users_to_album(
            id, album_users=album_users, request_options=request_options
        )
        return _response.data
