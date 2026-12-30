

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.album_chapter import AlbumChapter
from ..types.album_media import AlbumMedia
from ..types.album_meta import AlbumMeta
from ..types.date_range import DateRange
from ..types.print_bundle import PrintBundle
from ..types.segment import Segment
from ..types.segment_outline import SegmentOutline
from ..types.step_page_layout import StepPageLayout
from ..types.step_read import StepRead
from .raw_client import AsyncRawAlbumsClient, RawAlbumsClient
from .types.album_update_hidden_headers_item import AlbumUpdateHiddenHeadersItem
from .types.album_update_media_resolution_warning_preset import AlbumUpdateMediaResolutionWarningPreset
from .types.boundary_adjust_handle import BoundaryAdjustHandle
from .types.generate_chapters_pdf_response_item import GenerateChaptersPdfResponseItem
from .types.generate_pdf_response_item import GeneratePdfResponseItem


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

    def download_pdf(self, token: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        token : str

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
        client.albums.download_pdf(
            token="token",
        )
        """
        _response = self._raw_client.download_pdf(token, request_options=request_options)
        return _response.data

    def read_album(self, aid: str, *, request_options: typing.Optional[RequestOptions] = None) -> AlbumMeta:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumMeta
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.albums.read_album(
            aid="aid",
        )
        """
        _response = self._raw_client.read_album(aid, request_options=request_options)
        return _response.data

    def update_album(
        self,
        aid: str,
        *,
        colors: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        hidden_steps: typing.Optional[typing.Sequence[int]] = OMIT,
        hidden_headers: typing.Optional[typing.Sequence[AlbumUpdateHiddenHeadersItem]] = OMIT,
        maps_ranges: typing.Optional[typing.Sequence[DateRange]] = OMIT,
        chapters: typing.Optional[typing.Sequence[AlbumChapter]] = OMIT,
        font: typing.Optional[str] = OMIT,
        body_font: typing.Optional[str] = OMIT,
        safe_margin_mm: typing.Optional[int] = OMIT,
        show_page_numbers: typing.Optional[bool] = OMIT,
        interior_bleed_mm: typing.Optional[float] = OMIT,
        cover_bleed_mm: typing.Optional[float] = OMIT,
        media_resolution_warning_preset: typing.Optional[AlbumUpdateMediaResolutionWarningPreset] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumMeta:
        """
        Parameters
        ----------
        aid : str

        colors : typing.Optional[typing.Dict[str, typing.Any]]

        hidden_steps : typing.Optional[typing.Sequence[int]]

        hidden_headers : typing.Optional[typing.Sequence[AlbumUpdateHiddenHeadersItem]]

        maps_ranges : typing.Optional[typing.Sequence[DateRange]]

        chapters : typing.Optional[typing.Sequence[AlbumChapter]]

        font : typing.Optional[str]

        body_font : typing.Optional[str]

        safe_margin_mm : typing.Optional[int]

        show_page_numbers : typing.Optional[bool]

        interior_bleed_mm : typing.Optional[float]

        cover_bleed_mm : typing.Optional[float]

        media_resolution_warning_preset : typing.Optional[AlbumUpdateMediaResolutionWarningPreset]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumMeta
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.albums.update_album(
            aid="aid",
        )
        """
        _response = self._raw_client.update_album(
            aid,
            colors=colors,
            hidden_steps=hidden_steps,
            hidden_headers=hidden_headers,
            maps_ranges=maps_ranges,
            chapters=chapters,
            font=font,
            body_font=body_font,
            safe_margin_mm=safe_margin_mm,
            show_page_numbers=show_page_numbers,
            interior_bleed_mm=interior_bleed_mm,
            cover_bleed_mm=cover_bleed_mm,
            media_resolution_warning_preset=media_resolution_warning_preset,
            request_options=request_options,
        )
        return _response.data

    def read_media(
        self, aid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AlbumMedia]:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AlbumMedia]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.albums.read_media(
            aid="aid",
        )
        """
        _response = self._raw_client.read_media(aid, request_options=request_options)
        return _response.data

    def read_steps(self, aid: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[StepRead]:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[StepRead]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.albums.read_steps(
            aid="aid",
        )
        """
        _response = self._raw_client.read_steps(aid, request_options=request_options)
        return _response.data

    def read_segments(
        self, aid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SegmentOutline]:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SegmentOutline]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.albums.read_segments(
            aid="aid",
        )
        """
        _response = self._raw_client.read_segments(aid, request_options=request_options)
        return _response.data

    def read_segment_points(
        self, aid: str, *, from_time: float, to_time: float, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Segment]:
        """
        Parameters
        ----------
        aid : str

        from_time : float

        to_time : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Segment]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.albums.read_segment_points(
            aid="aid",
            from_time=1.1,
            to_time=1.1,
        )
        """
        _response = self._raw_client.read_segment_points(
            aid, from_time=from_time, to_time=to_time, request_options=request_options
        )
        return _response.data

    def update_step(
        self,
        aid: str,
        sid: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StepRead:
        """
        Parameters
        ----------
        aid : str

        sid : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StepRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.albums.update_step(
            aid="aid",
            sid=1,
        )
        """
        _response = self._raw_client.update_step(
            aid, sid, name=name, description=description, request_options=request_options
        )
        return _response.data

    def update_step_media_layout(
        self,
        aid: str,
        sid: int,
        *,
        pages: typing.Sequence[StepPageLayout],
        unused: typing.Sequence[str],
        cover: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StepRead:
        """
        Parameters
        ----------
        aid : str

        sid : int

        pages : typing.Sequence[StepPageLayout]

        unused : typing.Sequence[str]

        cover : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StepRead
            Successful Response

        Examples
        --------
        from fern import FernApi, StepPageKind, StepPageLayout

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.albums.update_step_media_layout(
            aid="aid",
            sid=1,
            pages=[
                StepPageLayout(
                    kind=StepPageKind.GRID,
                    media=["media"],
                )
            ],
            unused=["unused"],
        )
        """
        _response = self._raw_client.update_step_media_layout(
            aid, sid, pages=pages, unused=unused, cover=cover, request_options=request_options
        )
        return _response.data

    def adjust_segment_boundary(
        self,
        aid: str,
        *,
        start_time: float,
        end_time: float,
        handle: BoundaryAdjustHandle,
        new_boundary_time: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SegmentOutline]:
        """
        Parameters
        ----------
        aid : str

        start_time : float

        end_time : float

        handle : BoundaryAdjustHandle

        new_boundary_time : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SegmentOutline]
            Successful Response

        Examples
        --------
        from fern.albums import BoundaryAdjustHandle

        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.albums.adjust_segment_boundary(
            aid="aid",
            start_time=1.1,
            end_time=1.1,
            handle=BoundaryAdjustHandle.START,
            new_boundary_time=1.1,
        )
        """
        _response = self._raw_client.adjust_segment_boundary(
            aid,
            start_time=start_time,
            end_time=end_time,
            handle=handle,
            new_boundary_time=new_boundary_time,
            request_options=request_options,
        )
        return _response.data

    def read_print_bundle(
        self, aid: str, *, chapter: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> PrintBundle:
        """
        Parameters
        ----------
        aid : str

        chapter : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrintBundle
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.albums.read_print_bundle(
            aid="aid",
        )
        """
        _response = self._raw_client.read_print_bundle(aid, chapter=chapter, request_options=request_options)
        return _response.data

    def generate_pdf(
        self,
        aid: str,
        *,
        dark: typing.Optional[bool] = None,
        chapter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[typing.List[GeneratePdfResponseItem]]:
        """
        Parameters
        ----------
        aid : str

        dark : typing.Optional[bool]

        chapter : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[typing.List[GeneratePdfResponseItem]]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        response = client.albums.generate_pdf(
            aid="aid",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.generate_pdf(aid, dark=dark, chapter=chapter, request_options=request_options) as r:
            yield from r.data

    def generate_chapters_pdf(
        self,
        aid: str,
        *,
        dark: typing.Optional[bool] = None,
        separate: typing.Optional[bool] = None,
        chapters: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[typing.List[GenerateChaptersPdfResponseItem]]:
        """
        Parameters
        ----------
        aid : str

        dark : typing.Optional[bool]

        separate : typing.Optional[bool]

        chapters : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[typing.List[GenerateChaptersPdfResponseItem]]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        response = client.albums.generate_chapters_pdf(
            aid="aid",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.generate_chapters_pdf(
            aid, dark=dark, separate=separate, chapters=chapters, request_options=request_options
        ) as r:
            yield from r.data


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

    async def download_pdf(self, token: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        token : str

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
            await client.albums.download_pdf(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_pdf(token, request_options=request_options)
        return _response.data

    async def read_album(self, aid: str, *, request_options: typing.Optional[RequestOptions] = None) -> AlbumMeta:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumMeta
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.albums.read_album(
                aid="aid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_album(aid, request_options=request_options)
        return _response.data

    async def update_album(
        self,
        aid: str,
        *,
        colors: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        hidden_steps: typing.Optional[typing.Sequence[int]] = OMIT,
        hidden_headers: typing.Optional[typing.Sequence[AlbumUpdateHiddenHeadersItem]] = OMIT,
        maps_ranges: typing.Optional[typing.Sequence[DateRange]] = OMIT,
        chapters: typing.Optional[typing.Sequence[AlbumChapter]] = OMIT,
        font: typing.Optional[str] = OMIT,
        body_font: typing.Optional[str] = OMIT,
        safe_margin_mm: typing.Optional[int] = OMIT,
        show_page_numbers: typing.Optional[bool] = OMIT,
        interior_bleed_mm: typing.Optional[float] = OMIT,
        cover_bleed_mm: typing.Optional[float] = OMIT,
        media_resolution_warning_preset: typing.Optional[AlbumUpdateMediaResolutionWarningPreset] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlbumMeta:
        """
        Parameters
        ----------
        aid : str

        colors : typing.Optional[typing.Dict[str, typing.Any]]

        hidden_steps : typing.Optional[typing.Sequence[int]]

        hidden_headers : typing.Optional[typing.Sequence[AlbumUpdateHiddenHeadersItem]]

        maps_ranges : typing.Optional[typing.Sequence[DateRange]]

        chapters : typing.Optional[typing.Sequence[AlbumChapter]]

        font : typing.Optional[str]

        body_font : typing.Optional[str]

        safe_margin_mm : typing.Optional[int]

        show_page_numbers : typing.Optional[bool]

        interior_bleed_mm : typing.Optional[float]

        cover_bleed_mm : typing.Optional[float]

        media_resolution_warning_preset : typing.Optional[AlbumUpdateMediaResolutionWarningPreset]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlbumMeta
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.albums.update_album(
                aid="aid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_album(
            aid,
            colors=colors,
            hidden_steps=hidden_steps,
            hidden_headers=hidden_headers,
            maps_ranges=maps_ranges,
            chapters=chapters,
            font=font,
            body_font=body_font,
            safe_margin_mm=safe_margin_mm,
            show_page_numbers=show_page_numbers,
            interior_bleed_mm=interior_bleed_mm,
            cover_bleed_mm=cover_bleed_mm,
            media_resolution_warning_preset=media_resolution_warning_preset,
            request_options=request_options,
        )
        return _response.data

    async def read_media(
        self, aid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AlbumMedia]:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AlbumMedia]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.albums.read_media(
                aid="aid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_media(aid, request_options=request_options)
        return _response.data

    async def read_steps(
        self, aid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[StepRead]:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[StepRead]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.albums.read_steps(
                aid="aid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_steps(aid, request_options=request_options)
        return _response.data

    async def read_segments(
        self, aid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SegmentOutline]:
        """
        Parameters
        ----------
        aid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SegmentOutline]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.albums.read_segments(
                aid="aid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_segments(aid, request_options=request_options)
        return _response.data

    async def read_segment_points(
        self, aid: str, *, from_time: float, to_time: float, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Segment]:
        """
        Parameters
        ----------
        aid : str

        from_time : float

        to_time : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Segment]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.albums.read_segment_points(
                aid="aid",
                from_time=1.1,
                to_time=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_segment_points(
            aid, from_time=from_time, to_time=to_time, request_options=request_options
        )
        return _response.data

    async def update_step(
        self,
        aid: str,
        sid: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StepRead:
        """
        Parameters
        ----------
        aid : str

        sid : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StepRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.albums.update_step(
                aid="aid",
                sid=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_step(
            aid, sid, name=name, description=description, request_options=request_options
        )
        return _response.data

    async def update_step_media_layout(
        self,
        aid: str,
        sid: int,
        *,
        pages: typing.Sequence[StepPageLayout],
        unused: typing.Sequence[str],
        cover: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StepRead:
        """
        Parameters
        ----------
        aid : str

        sid : int

        pages : typing.Sequence[StepPageLayout]

        unused : typing.Sequence[str]

        cover : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StepRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, StepPageKind, StepPageLayout

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.albums.update_step_media_layout(
                aid="aid",
                sid=1,
                pages=[
                    StepPageLayout(
                        kind=StepPageKind.GRID,
                        media=["media"],
                    )
                ],
                unused=["unused"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_step_media_layout(
            aid, sid, pages=pages, unused=unused, cover=cover, request_options=request_options
        )
        return _response.data

    async def adjust_segment_boundary(
        self,
        aid: str,
        *,
        start_time: float,
        end_time: float,
        handle: BoundaryAdjustHandle,
        new_boundary_time: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[SegmentOutline]:
        """
        Parameters
        ----------
        aid : str

        start_time : float

        end_time : float

        handle : BoundaryAdjustHandle

        new_boundary_time : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SegmentOutline]
            Successful Response

        Examples
        --------
        import asyncio

        from fern.albums import BoundaryAdjustHandle

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.albums.adjust_segment_boundary(
                aid="aid",
                start_time=1.1,
                end_time=1.1,
                handle=BoundaryAdjustHandle.START,
                new_boundary_time=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.adjust_segment_boundary(
            aid,
            start_time=start_time,
            end_time=end_time,
            handle=handle,
            new_boundary_time=new_boundary_time,
            request_options=request_options,
        )
        return _response.data

    async def read_print_bundle(
        self, aid: str, *, chapter: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> PrintBundle:
        """
        Parameters
        ----------
        aid : str

        chapter : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrintBundle
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.albums.read_print_bundle(
                aid="aid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_print_bundle(aid, chapter=chapter, request_options=request_options)
        return _response.data

    async def generate_pdf(
        self,
        aid: str,
        *,
        dark: typing.Optional[bool] = None,
        chapter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[typing.List[GeneratePdfResponseItem]]:
        """
        Parameters
        ----------
        aid : str

        dark : typing.Optional[bool]

        chapter : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[typing.List[GeneratePdfResponseItem]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            response = client.albums.generate_pdf(
                aid="aid",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.generate_pdf(aid, dark=dark, chapter=chapter, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def generate_chapters_pdf(
        self,
        aid: str,
        *,
        dark: typing.Optional[bool] = None,
        separate: typing.Optional[bool] = None,
        chapters: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[typing.List[GenerateChaptersPdfResponseItem]]:
        """
        Parameters
        ----------
        aid : str

        dark : typing.Optional[bool]

        separate : typing.Optional[bool]

        chapters : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[typing.List[GenerateChaptersPdfResponseItem]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            response = client.albums.generate_chapters_pdf(
                aid="aid",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.generate_chapters_pdf(
            aid, dark=dark, separate=separate, chapters=chapters, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk
