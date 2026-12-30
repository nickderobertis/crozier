

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.asset_ids_response_dto import AssetIdsResponseDto
from ..types.shared_link_response_dto import SharedLinkResponseDto
from ..types.shared_link_type import SharedLinkType
from .raw_client import AsyncRawSharedLinksClient, RawSharedLinksClient


OMIT = typing.cast(typing.Any, ...)


class SharedLinksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSharedLinksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSharedLinksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSharedLinksClient
        """
        return self._raw_client

    def get_all_shared_links(
        self,
        *,
        album_id: typing.Optional[str] = None,
        id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SharedLinkResponseDto]:
        """
        Retrieve a list of all shared links.

        Parameters
        ----------
        album_id : typing.Optional[str]
            Filter by album ID

        id : typing.Optional[str]
            Filter by shared link ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SharedLinkResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.shared_links.get_all_shared_links()
        """
        _response = self._raw_client.get_all_shared_links(album_id=album_id, id=id, request_options=request_options)
        return _response.data

    def create_shared_link(
        self,
        *,
        type: SharedLinkType,
        album_id: typing.Optional[str] = OMIT,
        allow_download: typing.Optional[bool] = OMIT,
        allow_upload: typing.Optional[bool] = OMIT,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        description: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        password: typing.Optional[str] = OMIT,
        show_metadata: typing.Optional[bool] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SharedLinkResponseDto:
        """
        Create a new shared link.

        Parameters
        ----------
        type : SharedLinkType

        album_id : typing.Optional[str]
            Album ID (for album sharing)

        allow_download : typing.Optional[bool]
            Allow downloads

        allow_upload : typing.Optional[bool]
            Allow uploads

        asset_ids : typing.Optional[typing.Sequence[str]]
            Asset IDs (for individual assets)

        description : typing.Optional[str]
            Link description

        expires_at : typing.Optional[dt.datetime]
            Expiration date

        password : typing.Optional[str]
            Link password

        show_metadata : typing.Optional[bool]
            Show metadata

        slug : typing.Optional[str]
            Custom URL slug

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SharedLinkResponseDto


        Examples
        --------
        from fern import FernApi, SharedLinkType

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.shared_links.create_shared_link(
            type=SharedLinkType.ALBUM,
        )
        """
        _response = self._raw_client.create_shared_link(
            type=type,
            album_id=album_id,
            allow_download=allow_download,
            allow_upload=allow_upload,
            asset_ids=asset_ids,
            description=description,
            expires_at=expires_at,
            password=password,
            show_metadata=show_metadata,
            slug=slug,
            request_options=request_options,
        )
        return _response.data

    def shared_link_login(
        self,
        *,
        password: str,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SharedLinkResponseDto:
        """
        Login to a password protected shared link

        Parameters
        ----------
        password : str
            Shared link password

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SharedLinkResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.shared_links.shared_link_login(
            password="password",
        )
        """
        _response = self._raw_client.shared_link_login(
            password=password, key=key, slug=slug, request_options=request_options
        )
        return _response.data

    def get_my_shared_link(
        self,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SharedLinkResponseDto:
        """
        Retrieve the current shared link associated with authentication method.

        Parameters
        ----------
        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SharedLinkResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.shared_links.get_my_shared_link()
        """
        _response = self._raw_client.get_my_shared_link(key=key, slug=slug, request_options=request_options)
        return _response.data

    def get_shared_link_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SharedLinkResponseDto:
        """
        Retrieve a specific shared link by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SharedLinkResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.shared_links.get_shared_link_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_shared_link_by_id(id, request_options=request_options)
        return _response.data

    def remove_shared_link(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific shared link by its ID.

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
        client.shared_links.remove_shared_link(
            id="id",
        )
        """
        _response = self._raw_client.remove_shared_link(id, request_options=request_options)
        return _response.data

    def update_shared_link(
        self,
        id: str,
        *,
        allow_download: typing.Optional[bool] = OMIT,
        allow_upload: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        password: typing.Optional[str] = OMIT,
        show_metadata: typing.Optional[bool] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SharedLinkResponseDto:
        """
        Update an existing shared link by its ID.

        Parameters
        ----------
        id : str

        allow_download : typing.Optional[bool]
            Allow downloads

        allow_upload : typing.Optional[bool]
            Allow uploads

        description : typing.Optional[str]
            Link description

        expires_at : typing.Optional[dt.datetime]
            Expiration date

        password : typing.Optional[str]
            Link password

        show_metadata : typing.Optional[bool]
            Show metadata

        slug : typing.Optional[str]
            Custom URL slug

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SharedLinkResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.shared_links.update_shared_link(
            id="id",
        )
        """
        _response = self._raw_client.update_shared_link(
            id,
            allow_download=allow_download,
            allow_upload=allow_upload,
            description=description,
            expires_at=expires_at,
            password=password,
            show_metadata=show_metadata,
            slug=slug,
            request_options=request_options,
        )
        return _response.data

    def add_shared_link_assets(
        self, id: str, *, asset_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetIdsResponseDto]:
        """
        Add assets to a specific shared link by its ID. This endpoint is only relevant for shared link of type individual.

        Parameters
        ----------
        id : str

        asset_ids : typing.Sequence[str]
            Asset IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetIdsResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.shared_links.add_shared_link_assets(
            id="id",
            asset_ids=["assetIds"],
        )
        """
        _response = self._raw_client.add_shared_link_assets(id, asset_ids=asset_ids, request_options=request_options)
        return _response.data

    def remove_shared_link_assets(
        self, id: str, *, asset_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetIdsResponseDto]:
        """
        Remove assets from a specific shared link by its ID. This endpoint is only relevant for shared link of type individual.

        Parameters
        ----------
        id : str

        asset_ids : typing.Sequence[str]
            Asset IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetIdsResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.shared_links.remove_shared_link_assets(
            id="id",
            asset_ids=["assetIds"],
        )
        """
        _response = self._raw_client.remove_shared_link_assets(id, asset_ids=asset_ids, request_options=request_options)
        return _response.data


class AsyncSharedLinksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSharedLinksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSharedLinksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSharedLinksClient
        """
        return self._raw_client

    async def get_all_shared_links(
        self,
        *,
        album_id: typing.Optional[str] = None,
        id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SharedLinkResponseDto]:
        """
        Retrieve a list of all shared links.

        Parameters
        ----------
        album_id : typing.Optional[str]
            Filter by album ID

        id : typing.Optional[str]
            Filter by shared link ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SharedLinkResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.shared_links.get_all_shared_links()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_shared_links(
            album_id=album_id, id=id, request_options=request_options
        )
        return _response.data

    async def create_shared_link(
        self,
        *,
        type: SharedLinkType,
        album_id: typing.Optional[str] = OMIT,
        allow_download: typing.Optional[bool] = OMIT,
        allow_upload: typing.Optional[bool] = OMIT,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        description: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        password: typing.Optional[str] = OMIT,
        show_metadata: typing.Optional[bool] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SharedLinkResponseDto:
        """
        Create a new shared link.

        Parameters
        ----------
        type : SharedLinkType

        album_id : typing.Optional[str]
            Album ID (for album sharing)

        allow_download : typing.Optional[bool]
            Allow downloads

        allow_upload : typing.Optional[bool]
            Allow uploads

        asset_ids : typing.Optional[typing.Sequence[str]]
            Asset IDs (for individual assets)

        description : typing.Optional[str]
            Link description

        expires_at : typing.Optional[dt.datetime]
            Expiration date

        password : typing.Optional[str]
            Link password

        show_metadata : typing.Optional[bool]
            Show metadata

        slug : typing.Optional[str]
            Custom URL slug

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SharedLinkResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SharedLinkType

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.shared_links.create_shared_link(
                type=SharedLinkType.ALBUM,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_shared_link(
            type=type,
            album_id=album_id,
            allow_download=allow_download,
            allow_upload=allow_upload,
            asset_ids=asset_ids,
            description=description,
            expires_at=expires_at,
            password=password,
            show_metadata=show_metadata,
            slug=slug,
            request_options=request_options,
        )
        return _response.data

    async def shared_link_login(
        self,
        *,
        password: str,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SharedLinkResponseDto:
        """
        Login to a password protected shared link

        Parameters
        ----------
        password : str
            Shared link password

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SharedLinkResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.shared_links.shared_link_login(
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.shared_link_login(
            password=password, key=key, slug=slug, request_options=request_options
        )
        return _response.data

    async def get_my_shared_link(
        self,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SharedLinkResponseDto:
        """
        Retrieve the current shared link associated with authentication method.

        Parameters
        ----------
        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SharedLinkResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.shared_links.get_my_shared_link()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_my_shared_link(key=key, slug=slug, request_options=request_options)
        return _response.data

    async def get_shared_link_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SharedLinkResponseDto:
        """
        Retrieve a specific shared link by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SharedLinkResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.shared_links.get_shared_link_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_shared_link_by_id(id, request_options=request_options)
        return _response.data

    async def remove_shared_link(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific shared link by its ID.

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
            await client.shared_links.remove_shared_link(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_shared_link(id, request_options=request_options)
        return _response.data

    async def update_shared_link(
        self,
        id: str,
        *,
        allow_download: typing.Optional[bool] = OMIT,
        allow_upload: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[dt.datetime] = OMIT,
        password: typing.Optional[str] = OMIT,
        show_metadata: typing.Optional[bool] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SharedLinkResponseDto:
        """
        Update an existing shared link by its ID.

        Parameters
        ----------
        id : str

        allow_download : typing.Optional[bool]
            Allow downloads

        allow_upload : typing.Optional[bool]
            Allow uploads

        description : typing.Optional[str]
            Link description

        expires_at : typing.Optional[dt.datetime]
            Expiration date

        password : typing.Optional[str]
            Link password

        show_metadata : typing.Optional[bool]
            Show metadata

        slug : typing.Optional[str]
            Custom URL slug

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SharedLinkResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.shared_links.update_shared_link(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_shared_link(
            id,
            allow_download=allow_download,
            allow_upload=allow_upload,
            description=description,
            expires_at=expires_at,
            password=password,
            show_metadata=show_metadata,
            slug=slug,
            request_options=request_options,
        )
        return _response.data

    async def add_shared_link_assets(
        self, id: str, *, asset_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetIdsResponseDto]:
        """
        Add assets to a specific shared link by its ID. This endpoint is only relevant for shared link of type individual.

        Parameters
        ----------
        id : str

        asset_ids : typing.Sequence[str]
            Asset IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetIdsResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.shared_links.add_shared_link_assets(
                id="id",
                asset_ids=["assetIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_shared_link_assets(
            id, asset_ids=asset_ids, request_options=request_options
        )
        return _response.data

    async def remove_shared_link_assets(
        self, id: str, *, asset_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetIdsResponseDto]:
        """
        Remove assets from a specific shared link by its ID. This endpoint is only relevant for shared link of type individual.

        Parameters
        ----------
        id : str

        asset_ids : typing.Sequence[str]
            Asset IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetIdsResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.shared_links.remove_shared_link_assets(
                id="id",
                asset_ids=["assetIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_shared_link_assets(
            id, asset_ids=asset_ids, request_options=request_options
        )
        return _response.data
