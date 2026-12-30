

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.album_media import AlbumMedia
from ..types.import_completed import ImportCompleted
from ..types.picker_session_id import PickerSessionId
from .raw_client import AsyncRawExternalMediaClient, RawExternalMediaClient
from .types.add_device_request_context import AddDeviceRequestContext
from .types.add_google_media_response_item import AddGoogleMediaResponseItem
from .types.google_import_request_context import GoogleImportRequestContext


OMIT = typing.cast(typing.Any, ...)


class ExternalMediaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExternalMediaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExternalMediaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExternalMediaClient
        """
        return self._raw_client

    def add_device(
        self,
        aid: str,
        *,
        context: AddDeviceRequestContext,
        files: typing.List[core.File],
        step_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ImportCompleted:
        """
        Parameters
        ----------
        aid : str

        context : AddDeviceRequestContext

        files : typing.List[core.File]
            See core.File for more documentation

        step_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImportCompleted
            Successful Response

        Examples
        --------
        from fern.external_media import AddDeviceRequestContext

        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.external_media.add_device(
            aid="aid",
            context=AddDeviceRequestContext.STEP,
        )
        """
        _response = self._raw_client.add_device(
            aid, context=context, files=files, step_id=step_id, request_options=request_options
        )
        return _response.data

    def replace_device(
        self, aid: str, *, media_name: str, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AlbumMedia:
        """
        Parameters
        ----------
        aid : str

        media_name : str

        file : core.File
            See core.File for more documentation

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
        client.external_media.replace_device(
            aid="aid",
            media_name="media_name",
        )
        """
        _response = self._raw_client.replace_device(
            aid, media_name=media_name, file=file, request_options=request_options
        )
        return _response.data

    def undo_replacement(
        self, aid: str, media_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AlbumMedia:
        """
        Parameters
        ----------
        aid : str

        media_name : str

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
        client.external_media.undo_replacement(
            aid="aid",
            media_name="media_name",
        )
        """
        _response = self._raw_client.undo_replacement(aid, media_name, request_options=request_options)
        return _response.data

    def add_google_media(
        self,
        aid: str,
        *,
        context: GoogleImportRequestContext,
        session_id: PickerSessionId,
        step_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[typing.List[AddGoogleMediaResponseItem]]:
        """
        Parameters
        ----------
        aid : str

        context : GoogleImportRequestContext

        session_id : PickerSessionId

        step_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[typing.List[AddGoogleMediaResponseItem]]
            Successful Response

        Examples
        --------
        from fern.external_media import GoogleImportRequestContext

        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        response = client.external_media.add_google_media(
            aid="aid",
            context=GoogleImportRequestContext.STEP,
            session_id="session_id",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.add_google_media(
            aid, context=context, session_id=session_id, step_id=step_id, request_options=request_options
        ) as r:
            yield from r.data

    def replace_google_media(
        self,
        aid: str,
        *,
        media_name: str,
        session_id: PickerSessionId,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumMedia:
        """
        Parameters
        ----------
        aid : str

        media_name : str

        session_id : PickerSessionId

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
        client.external_media.replace_google_media(
            aid="aid",
            media_name="media_name",
            session_id="session_id",
        )
        """
        _response = self._raw_client.replace_google_media(
            aid, media_name=media_name, session_id=session_id, request_options=request_options
        )
        return _response.data


class AsyncExternalMediaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExternalMediaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExternalMediaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExternalMediaClient
        """
        return self._raw_client

    async def add_device(
        self,
        aid: str,
        *,
        context: AddDeviceRequestContext,
        files: typing.List[core.File],
        step_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ImportCompleted:
        """
        Parameters
        ----------
        aid : str

        context : AddDeviceRequestContext

        files : typing.List[core.File]
            See core.File for more documentation

        step_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImportCompleted
            Successful Response

        Examples
        --------
        import asyncio

        from fern.external_media import AddDeviceRequestContext

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.external_media.add_device(
                aid="aid",
                context=AddDeviceRequestContext.STEP,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_device(
            aid, context=context, files=files, step_id=step_id, request_options=request_options
        )
        return _response.data

    async def replace_device(
        self, aid: str, *, media_name: str, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AlbumMedia:
        """
        Parameters
        ----------
        aid : str

        media_name : str

        file : core.File
            See core.File for more documentation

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
            await client.external_media.replace_device(
                aid="aid",
                media_name="media_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.replace_device(
            aid, media_name=media_name, file=file, request_options=request_options
        )
        return _response.data

    async def undo_replacement(
        self, aid: str, media_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AlbumMedia:
        """
        Parameters
        ----------
        aid : str

        media_name : str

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
            await client.external_media.undo_replacement(
                aid="aid",
                media_name="media_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.undo_replacement(aid, media_name, request_options=request_options)
        return _response.data

    async def add_google_media(
        self,
        aid: str,
        *,
        context: GoogleImportRequestContext,
        session_id: PickerSessionId,
        step_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[typing.List[AddGoogleMediaResponseItem]]:
        """
        Parameters
        ----------
        aid : str

        context : GoogleImportRequestContext

        session_id : PickerSessionId

        step_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[typing.List[AddGoogleMediaResponseItem]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern.external_media import GoogleImportRequestContext

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            response = client.external_media.add_google_media(
                aid="aid",
                context=GoogleImportRequestContext.STEP,
                session_id="session_id",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.add_google_media(
            aid, context=context, session_id=session_id, step_id=step_id, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def replace_google_media(
        self,
        aid: str,
        *,
        media_name: str,
        session_id: PickerSessionId,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumMedia:
        """
        Parameters
        ----------
        aid : str

        media_name : str

        session_id : PickerSessionId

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
            await client.external_media.replace_google_media(
                aid="aid",
                media_name="media_name",
                session_id="session_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.replace_google_media(
            aid, media_name=media_name, session_id=session_id, request_options=request_options
        )
        return _response.data
