

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.media import Media
from ..types.media_page import MediaPage
from ..types.resource_id import ResourceId
from .raw_client import AsyncRawMediaClient, RawMediaClient


OMIT = typing.cast(typing.Any, ...)


class MediaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMediaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMediaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMediaClient
        """
        return self._raw_client

    def find_media(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        filter: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MediaPage:
        """
        Find media files created by user

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        filter : typing.Optional[str]
            value to filter file names again; this value is used to check if the filename contains the filter value.

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.media.find_media()
        """
        _response = self._raw_client.find_media(
            limit=limit, offset=offset, filter=filter, fields=fields, request_options=request_options
        )
        return _response.data

    def create_media(
        self,
        *,
        file: core.File,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Uploads media file to account, acceptable media formats: bmp, gif, jpg, m4a, mp3, mp4, png, wav

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        name : typing.Optional[str]
            A name of a media file

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.media.create_media()
        """
        _response = self._raw_client.create_media(file=file, name=name, request_options=request_options)
        return _response.data

    def get_media_data_by_key(
        self, key: str, extension: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Download a media file. Available types of files: bmp, gif, jpg, m4a, mp3, mp4, png, wav. Content type in response depends on 'extension' parameter, e.g. image/jpeg, image/png, audio/mp3, etc

        Parameters
        ----------
        key : str
            A hash-key of a media resource

        extension : str
            Media file type, available types: bmp, gif, jpg, m4a, mp3, mp4, png, wav

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.media.get_media_data_by_key(
            key="key",
            extension="extension",
        )
        """
        with self._raw_client.get_media_data_by_key(key, extension, request_options=request_options) as r:
            yield from r.data

    def get_media(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Media:
        """
        Get media resource by id

        Parameters
        ----------
        id : int
            An id of a media resource

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Media
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.media.get_media(
            id=1000000,
        )
        """
        _response = self._raw_client.get_media(id, fields=fields, request_options=request_options)
        return _response.data

    def get_media_data(
        self, id: int, extension: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Download a media file. Available types of files: bmp, gif, jpg, m4a, mp3, mp4, png, wav. Content type in response depends on 'extension' parameter, e.g. image/jpeg, image/png, audio/mp3, etc

        Parameters
        ----------
        id : int
            An id of a media resource

        extension : str
            Media file type. Available types: bmp, gif, jpg, m4a, mp3, mp4, png, wav

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.media.get_media_data(
            id=1000000,
            extension="extension",
        )
        """
        with self._raw_client.get_media_data(id, extension, request_options=request_options) as r:
            yield from r.data

    def get_media_data_binary(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Download a MP3 media, endpoint returns application/binary content-type

        Parameters
        ----------
        id : int
            An id of a media resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.media.get_media_data_binary(
            id=1000000,
        )
        """
        _response = self._raw_client.get_media_data_binary(id, request_options=request_options)
        return _response.data


class AsyncMediaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMediaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMediaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMediaClient
        """
        return self._raw_client

    async def find_media(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        filter: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MediaPage:
        """
        Find media files created by user

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        filter : typing.Optional[str]
            value to filter file names again; this value is used to check if the filename contains the filter value.

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaPage
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.media.find_media()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_media(
            limit=limit, offset=offset, filter=filter, fields=fields, request_options=request_options
        )
        return _response.data

    async def create_media(
        self,
        *,
        file: core.File,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Uploads media file to account, acceptable media formats: bmp, gif, jpg, m4a, mp3, mp4, png, wav

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        name : typing.Optional[str]
            A name of a media file

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.media.create_media()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_media(file=file, name=name, request_options=request_options)
        return _response.data

    async def get_media_data_by_key(
        self, key: str, extension: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Download a media file. Available types of files: bmp, gif, jpg, m4a, mp3, mp4, png, wav. Content type in response depends on 'extension' parameter, e.g. image/jpeg, image/png, audio/mp3, etc

        Parameters
        ----------
        key : str
            A hash-key of a media resource

        extension : str
            Media file type, available types: bmp, gif, jpg, m4a, mp3, mp4, png, wav

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.media.get_media_data_by_key(
                key="key",
                extension="extension",
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_media_data_by_key(key, extension, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_media(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Media:
        """
        Get media resource by id

        Parameters
        ----------
        id : int
            An id of a media resource

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Media
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.media.get_media(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_media(id, fields=fields, request_options=request_options)
        return _response.data

    async def get_media_data(
        self, id: int, extension: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Download a media file. Available types of files: bmp, gif, jpg, m4a, mp3, mp4, png, wav. Content type in response depends on 'extension' parameter, e.g. image/jpeg, image/png, audio/mp3, etc

        Parameters
        ----------
        id : int
            An id of a media resource

        extension : str
            Media file type. Available types: bmp, gif, jpg, m4a, mp3, mp4, png, wav

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.media.get_media_data(
                id=1000000,
                extension="extension",
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_media_data(id, extension, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_media_data_binary(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Download a MP3 media, endpoint returns application/binary content-type

        Parameters
        ----------
        id : int
            An id of a media resource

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.media.get_media_data_binary(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_media_data_binary(id, request_options=request_options)
        return _response.data
