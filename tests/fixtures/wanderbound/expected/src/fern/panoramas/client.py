

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.album_media import AlbumMedia
from .raw_client import AsyncRawPanoramasClient, RawPanoramasClient


OMIT = typing.cast(typing.Any, ...)


class PanoramasClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPanoramasClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPanoramasClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPanoramasClient
        """
        return self._raw_client

    def update_panorama(
        self,
        aid: str,
        name: str,
        *,
        yaw: typing.Optional[float] = OMIT,
        pitch: typing.Optional[float] = OMIT,
        perspective_fov: typing.Optional[float] = OMIT,
        zoom: typing.Optional[float] = OMIT,
        aspect_ratio: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumMedia:
        """
        Parameters
        ----------
        aid : str

        name : str

        yaw : typing.Optional[float]

        pitch : typing.Optional[float]

        perspective_fov : typing.Optional[float]

        zoom : typing.Optional[float]

        aspect_ratio : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumMedia
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.panoramas.update_panorama(
            aid="aid",
            name="name",
        )
        """
        _response = self._raw_client.update_panorama(
            aid,
            name,
            yaw=yaw,
            pitch=pitch,
            perspective_fov=perspective_fov,
            zoom=zoom,
            aspect_ratio=aspect_ratio,
            request_options=request_options,
        )
        return _response.data

    def disable_panorama(
        self, aid: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AlbumMedia:
        """
        Parameters
        ----------
        aid : str

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumMedia
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.panoramas.disable_panorama(
            aid="aid",
            name="name",
        )
        """
        _response = self._raw_client.disable_panorama(aid, name, request_options=request_options)
        return _response.data

    def get_panorama_source(
        self, aid: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        aid : str

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.panoramas.get_panorama_source(
            aid="aid",
            name="name",
        )
        """
        _response = self._raw_client.get_panorama_source(aid, name, request_options=request_options)
        return _response.data

    def get_panorama_render(
        self, aid: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        aid : str

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.panoramas.get_panorama_render(
            aid="aid",
            name="name",
        )
        """
        _response = self._raw_client.get_panorama_render(aid, name, request_options=request_options)
        return _response.data


class AsyncPanoramasClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPanoramasClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPanoramasClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPanoramasClient
        """
        return self._raw_client

    async def update_panorama(
        self,
        aid: str,
        name: str,
        *,
        yaw: typing.Optional[float] = OMIT,
        pitch: typing.Optional[float] = OMIT,
        perspective_fov: typing.Optional[float] = OMIT,
        zoom: typing.Optional[float] = OMIT,
        aspect_ratio: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumMedia:
        """
        Parameters
        ----------
        aid : str

        name : str

        yaw : typing.Optional[float]

        pitch : typing.Optional[float]

        perspective_fov : typing.Optional[float]

        zoom : typing.Optional[float]

        aspect_ratio : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumMedia
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.panoramas.update_panorama(
                aid="aid",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_panorama(
            aid,
            name,
            yaw=yaw,
            pitch=pitch,
            perspective_fov=perspective_fov,
            zoom=zoom,
            aspect_ratio=aspect_ratio,
            request_options=request_options,
        )
        return _response.data

    async def disable_panorama(
        self, aid: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AlbumMedia:
        """
        Parameters
        ----------
        aid : str

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumMedia
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.panoramas.disable_panorama(
                aid="aid",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disable_panorama(aid, name, request_options=request_options)
        return _response.data

    async def get_panorama_source(
        self, aid: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        aid : str

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.panoramas.get_panorama_source(
                aid="aid",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_panorama_source(aid, name, request_options=request_options)
        return _response.data

    async def get_panorama_render(
        self, aid: str, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        aid : str

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.panoramas.get_panorama_render(
                aid="aid",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_panorama_render(aid, name, request_options=request_options)
        return _response.data
