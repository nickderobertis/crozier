

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.book import Book
from ..types.book_list_response import BookListResponse
from ..types.chapter_content_response import ChapterContentResponse
from ..types.chapter_list_response import ChapterListResponse
from .raw_client import AsyncRawBooksClient, RawBooksClient
from .types.proxy_image_request_decode_mode import ProxyImageRequestDecodeMode


OMIT = typing.cast(typing.Any, ...)


class BooksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBooksClient
        """
        return self._raw_client

    def list_books(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BookListResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookListResponse
            Book list.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.books.list_books()
        """
        _response = self._raw_client.list_books(page=page, page_size=page_size, request_options=request_options)
        return _response.data

    def create_book(
        self,
        *,
        book_url: str,
        origin: str,
        origin_name: str,
        name: str,
        author: str,
        type: int,
        toc_url: typing.Optional[str] = OMIT,
        kind: typing.Optional[str] = OMIT,
        custom_tag: typing.Optional[str] = OMIT,
        cover_url: typing.Optional[str] = OMIT,
        custom_cover_url: typing.Optional[str] = OMIT,
        intro: typing.Optional[str] = OMIT,
        custom_intro: typing.Optional[str] = OMIT,
        charset: typing.Optional[str] = OMIT,
        group: typing.Optional[int] = OMIT,
        latest_chapter_title: typing.Optional[str] = OMIT,
        latest_chapter_time: typing.Optional[int] = OMIT,
        last_check_time: typing.Optional[int] = OMIT,
        last_check_count: typing.Optional[int] = OMIT,
        total_chapter_num: typing.Optional[int] = OMIT,
        dur_chapter_title: typing.Optional[str] = OMIT,
        dur_chapter_index: typing.Optional[int] = OMIT,
        dur_chapter_pos: typing.Optional[int] = OMIT,
        dur_chapter_time: typing.Optional[int] = OMIT,
        word_count: typing.Optional[str] = OMIT,
        download_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        can_update: typing.Optional[bool] = OMIT,
        order: typing.Optional[int] = OMIT,
        origin_order: typing.Optional[int] = OMIT,
        variable: typing.Optional[str] = OMIT,
        sync_time: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Book:
        """
        Parameters
        ----------
        book_url : str

        origin : str

        origin_name : str

        name : str

        author : str

        type : int

        toc_url : typing.Optional[str]

        kind : typing.Optional[str]

        custom_tag : typing.Optional[str]

        cover_url : typing.Optional[str]

        custom_cover_url : typing.Optional[str]

        intro : typing.Optional[str]

        custom_intro : typing.Optional[str]

        charset : typing.Optional[str]

        group : typing.Optional[int]

        latest_chapter_title : typing.Optional[str]

        latest_chapter_time : typing.Optional[int]

        last_check_time : typing.Optional[int]

        last_check_count : typing.Optional[int]

        total_chapter_num : typing.Optional[int]

        dur_chapter_title : typing.Optional[str]

        dur_chapter_index : typing.Optional[int]

        dur_chapter_pos : typing.Optional[int]

        dur_chapter_time : typing.Optional[int]

        word_count : typing.Optional[str]

        download_urls : typing.Optional[typing.Sequence[str]]

        can_update : typing.Optional[bool]

        order : typing.Optional[int]

        origin_order : typing.Optional[int]

        variable : typing.Optional[str]

        sync_time : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Book
            Saved book.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.books.create_book(
            book_url="https://example.test/book/1",
            toc_url="https://example.test/book/1/toc",
            origin="https://example.test",
            origin_name="Example Source",
            name="Example Book",
            author="Example Author",
            kind="玄幻",
            cover_url="https://example.test/cover.jpg",
            intro="Example intro",
            type=0,
            group=0,
            latest_chapter_title="Chapter 100",
            latest_chapter_time=0,
            last_check_time=0,
            last_check_count=0,
            total_chapter_num=100,
            dur_chapter_title="Chapter 1",
            dur_chapter_index=1,
            dur_chapter_pos=0,
            dur_chapter_time=0,
            word_count="1000000",
            download_urls=[
                "https://example.test/book/1.epub",
                "https://cdn.example.test/book/1.epub",
            ],
            can_update=True,
            order=0,
            origin_order=0,
            variable="{}",
            sync_time=0,
        )
        """
        _response = self._raw_client.create_book(
            book_url=book_url,
            origin=origin,
            origin_name=origin_name,
            name=name,
            author=author,
            type=type,
            toc_url=toc_url,
            kind=kind,
            custom_tag=custom_tag,
            cover_url=cover_url,
            custom_cover_url=custom_cover_url,
            intro=intro,
            custom_intro=custom_intro,
            charset=charset,
            group=group,
            latest_chapter_title=latest_chapter_title,
            latest_chapter_time=latest_chapter_time,
            last_check_time=last_check_time,
            last_check_count=last_check_count,
            total_chapter_num=total_chapter_num,
            dur_chapter_title=dur_chapter_title,
            dur_chapter_index=dur_chapter_index,
            dur_chapter_pos=dur_chapter_pos,
            dur_chapter_time=dur_chapter_time,
            word_count=word_count,
            download_urls=download_urls,
            can_update=can_update,
            order=order,
            origin_order=origin_order,
            variable=variable,
            sync_time=sync_time,
            request_options=request_options,
        )
        return _response.data

    def get_book(self, book_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Book:
        """
        Parameters
        ----------
        book_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Book
            Book record.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.books.get_book(
            book_id="bookId",
        )
        """
        _response = self._raw_client.get_book(book_id, request_options=request_options)
        return _response.data

    def delete_book(self, book_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        book_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.books.delete_book(
            book_id="bookId",
        )
        """
        _response = self._raw_client.delete_book(book_id, request_options=request_options)
        return _response.data

    def refresh_book_info(self, book_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Book:
        """
        Parameters
        ----------
        book_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Book
            Refreshed book.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.books.refresh_book_info(
            book_id="bookId",
        )
        """
        _response = self._raw_client.refresh_book_info(book_id, request_options=request_options)
        return _response.data

    def refresh_book_toc(
        self, book_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChapterListResponse:
        """
        Parameters
        ----------
        book_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChapterListResponse
            Refreshed chapters.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.books.refresh_book_toc(
            book_id="bookId",
        )
        """
        _response = self._raw_client.refresh_book_toc(book_id, request_options=request_options)
        return _response.data

    def list_book_chapters(
        self, book_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChapterListResponse:
        """
        Parameters
        ----------
        book_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChapterListResponse
            Chapter list.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.books.list_book_chapters(
            book_id="bookId",
        )
        """
        _response = self._raw_client.list_book_chapters(book_id, request_options=request_options)
        return _response.data

    def get_book_chapter_content(
        self, book_id: str, index: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChapterContentResponse:
        """
        Parameters
        ----------
        book_id : str

        index : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChapterContentResponse
            Chapter content.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.books.get_book_chapter_content(
            book_id="bookId",
            index=1,
        )
        """
        _response = self._raw_client.get_book_chapter_content(book_id, index, request_options=request_options)
        return _response.data

    def export_book_txt(self, book_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        book_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Complete book text export.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.books.export_book_txt(
            book_id="bookId",
        )
        """
        _response = self._raw_client.export_book_txt(book_id, request_options=request_options)
        return _response.data

    def update_book_progress(
        self,
        book_id: str,
        *,
        name: str,
        author: str,
        dur_chapter_index: typing.Optional[int] = OMIT,
        dur_chapter_pos: typing.Optional[int] = OMIT,
        dur_chapter_title: typing.Optional[str] = OMIT,
        dur_chapter_time: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Book:
        """
        Parameters
        ----------
        book_id : str

        name : str

        author : str

        dur_chapter_index : typing.Optional[int]

        dur_chapter_pos : typing.Optional[int]

        dur_chapter_title : typing.Optional[str]

        dur_chapter_time : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Book
            Progress updated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.books.update_book_progress(
            book_id="bookId",
            name="name",
            author="author",
        )
        """
        _response = self._raw_client.update_book_progress(
            book_id,
            name=name,
            author=author,
            dur_chapter_index=dur_chapter_index,
            dur_chapter_pos=dur_chapter_pos,
            dur_chapter_title=dur_chapter_title,
            dur_chapter_time=dur_chapter_time,
            request_options=request_options,
        )
        return _response.data

    def proxy_image(
        self,
        *,
        url: str,
        book_id: typing.Optional[str] = None,
        source_id: typing.Optional[str] = None,
        decode_mode: typing.Optional[ProxyImageRequestDecodeMode] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Fetches an image URL with the same timeout, redirect, response-size and SSRF policy used by normal source fetching.

        Parameters
        ----------
        url : str
            Absolute image URL to fetch.

        book_id : typing.Optional[str]
            Optional bookshelf book id for future book-scoped image caching.

        source_id : typing.Optional[str]
            Optional source id used to resolve image decode context.

        decode_mode : typing.Optional[ProxyImageRequestDecodeMode]
            Optional decode mode. `cover` uses `coverDecodeJs`; `content` uses `ruleContent.imageDecode`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Proxied image bytes.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.books.proxy_image(
            url="url",
        )
        """
        with self._raw_client.proxy_image(
            url=url, book_id=book_id, source_id=source_id, decode_mode=decode_mode, request_options=request_options
        ) as r:
            yield from r.data


class AsyncBooksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBooksClient
        """
        return self._raw_client

    async def list_books(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BookListResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookListResponse
            Book list.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.books.list_books()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_books(page=page, page_size=page_size, request_options=request_options)
        return _response.data

    async def create_book(
        self,
        *,
        book_url: str,
        origin: str,
        origin_name: str,
        name: str,
        author: str,
        type: int,
        toc_url: typing.Optional[str] = OMIT,
        kind: typing.Optional[str] = OMIT,
        custom_tag: typing.Optional[str] = OMIT,
        cover_url: typing.Optional[str] = OMIT,
        custom_cover_url: typing.Optional[str] = OMIT,
        intro: typing.Optional[str] = OMIT,
        custom_intro: typing.Optional[str] = OMIT,
        charset: typing.Optional[str] = OMIT,
        group: typing.Optional[int] = OMIT,
        latest_chapter_title: typing.Optional[str] = OMIT,
        latest_chapter_time: typing.Optional[int] = OMIT,
        last_check_time: typing.Optional[int] = OMIT,
        last_check_count: typing.Optional[int] = OMIT,
        total_chapter_num: typing.Optional[int] = OMIT,
        dur_chapter_title: typing.Optional[str] = OMIT,
        dur_chapter_index: typing.Optional[int] = OMIT,
        dur_chapter_pos: typing.Optional[int] = OMIT,
        dur_chapter_time: typing.Optional[int] = OMIT,
        word_count: typing.Optional[str] = OMIT,
        download_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        can_update: typing.Optional[bool] = OMIT,
        order: typing.Optional[int] = OMIT,
        origin_order: typing.Optional[int] = OMIT,
        variable: typing.Optional[str] = OMIT,
        sync_time: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Book:
        """
        Parameters
        ----------
        book_url : str

        origin : str

        origin_name : str

        name : str

        author : str

        type : int

        toc_url : typing.Optional[str]

        kind : typing.Optional[str]

        custom_tag : typing.Optional[str]

        cover_url : typing.Optional[str]

        custom_cover_url : typing.Optional[str]

        intro : typing.Optional[str]

        custom_intro : typing.Optional[str]

        charset : typing.Optional[str]

        group : typing.Optional[int]

        latest_chapter_title : typing.Optional[str]

        latest_chapter_time : typing.Optional[int]

        last_check_time : typing.Optional[int]

        last_check_count : typing.Optional[int]

        total_chapter_num : typing.Optional[int]

        dur_chapter_title : typing.Optional[str]

        dur_chapter_index : typing.Optional[int]

        dur_chapter_pos : typing.Optional[int]

        dur_chapter_time : typing.Optional[int]

        word_count : typing.Optional[str]

        download_urls : typing.Optional[typing.Sequence[str]]

        can_update : typing.Optional[bool]

        order : typing.Optional[int]

        origin_order : typing.Optional[int]

        variable : typing.Optional[str]

        sync_time : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Book
            Saved book.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.books.create_book(
                book_url="https://example.test/book/1",
                toc_url="https://example.test/book/1/toc",
                origin="https://example.test",
                origin_name="Example Source",
                name="Example Book",
                author="Example Author",
                kind="玄幻",
                cover_url="https://example.test/cover.jpg",
                intro="Example intro",
                type=0,
                group=0,
                latest_chapter_title="Chapter 100",
                latest_chapter_time=0,
                last_check_time=0,
                last_check_count=0,
                total_chapter_num=100,
                dur_chapter_title="Chapter 1",
                dur_chapter_index=1,
                dur_chapter_pos=0,
                dur_chapter_time=0,
                word_count="1000000",
                download_urls=[
                    "https://example.test/book/1.epub",
                    "https://cdn.example.test/book/1.epub",
                ],
                can_update=True,
                order=0,
                origin_order=0,
                variable="{}",
                sync_time=0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_book(
            book_url=book_url,
            origin=origin,
            origin_name=origin_name,
            name=name,
            author=author,
            type=type,
            toc_url=toc_url,
            kind=kind,
            custom_tag=custom_tag,
            cover_url=cover_url,
            custom_cover_url=custom_cover_url,
            intro=intro,
            custom_intro=custom_intro,
            charset=charset,
            group=group,
            latest_chapter_title=latest_chapter_title,
            latest_chapter_time=latest_chapter_time,
            last_check_time=last_check_time,
            last_check_count=last_check_count,
            total_chapter_num=total_chapter_num,
            dur_chapter_title=dur_chapter_title,
            dur_chapter_index=dur_chapter_index,
            dur_chapter_pos=dur_chapter_pos,
            dur_chapter_time=dur_chapter_time,
            word_count=word_count,
            download_urls=download_urls,
            can_update=can_update,
            order=order,
            origin_order=origin_order,
            variable=variable,
            sync_time=sync_time,
            request_options=request_options,
        )
        return _response.data

    async def get_book(self, book_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Book:
        """
        Parameters
        ----------
        book_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Book
            Book record.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.books.get_book(
                book_id="bookId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_book(book_id, request_options=request_options)
        return _response.data

    async def delete_book(self, book_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        book_id : str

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.books.delete_book(
                book_id="bookId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_book(book_id, request_options=request_options)
        return _response.data

    async def refresh_book_info(self, book_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Book:
        """
        Parameters
        ----------
        book_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Book
            Refreshed book.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.books.refresh_book_info(
                book_id="bookId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.refresh_book_info(book_id, request_options=request_options)
        return _response.data

    async def refresh_book_toc(
        self, book_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChapterListResponse:
        """
        Parameters
        ----------
        book_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChapterListResponse
            Refreshed chapters.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.books.refresh_book_toc(
                book_id="bookId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.refresh_book_toc(book_id, request_options=request_options)
        return _response.data

    async def list_book_chapters(
        self, book_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChapterListResponse:
        """
        Parameters
        ----------
        book_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChapterListResponse
            Chapter list.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.books.list_book_chapters(
                book_id="bookId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_book_chapters(book_id, request_options=request_options)
        return _response.data

    async def get_book_chapter_content(
        self, book_id: str, index: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChapterContentResponse:
        """
        Parameters
        ----------
        book_id : str

        index : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChapterContentResponse
            Chapter content.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.books.get_book_chapter_content(
                book_id="bookId",
                index=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_book_chapter_content(book_id, index, request_options=request_options)
        return _response.data

    async def export_book_txt(self, book_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        book_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Complete book text export.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.books.export_book_txt(
                book_id="bookId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_book_txt(book_id, request_options=request_options)
        return _response.data

    async def update_book_progress(
        self,
        book_id: str,
        *,
        name: str,
        author: str,
        dur_chapter_index: typing.Optional[int] = OMIT,
        dur_chapter_pos: typing.Optional[int] = OMIT,
        dur_chapter_title: typing.Optional[str] = OMIT,
        dur_chapter_time: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Book:
        """
        Parameters
        ----------
        book_id : str

        name : str

        author : str

        dur_chapter_index : typing.Optional[int]

        dur_chapter_pos : typing.Optional[int]

        dur_chapter_title : typing.Optional[str]

        dur_chapter_time : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Book
            Progress updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.books.update_book_progress(
                book_id="bookId",
                name="name",
                author="author",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_book_progress(
            book_id,
            name=name,
            author=author,
            dur_chapter_index=dur_chapter_index,
            dur_chapter_pos=dur_chapter_pos,
            dur_chapter_title=dur_chapter_title,
            dur_chapter_time=dur_chapter_time,
            request_options=request_options,
        )
        return _response.data

    async def proxy_image(
        self,
        *,
        url: str,
        book_id: typing.Optional[str] = None,
        source_id: typing.Optional[str] = None,
        decode_mode: typing.Optional[ProxyImageRequestDecodeMode] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Fetches an image URL with the same timeout, redirect, response-size and SSRF policy used by normal source fetching.

        Parameters
        ----------
        url : str
            Absolute image URL to fetch.

        book_id : typing.Optional[str]
            Optional bookshelf book id for future book-scoped image caching.

        source_id : typing.Optional[str]
            Optional source id used to resolve image decode context.

        decode_mode : typing.Optional[ProxyImageRequestDecodeMode]
            Optional decode mode. `cover` uses `coverDecodeJs`; `content` uses `ruleContent.imageDecode`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Proxied image bytes.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.books.proxy_image(
                url="url",
            )


        asyncio.run(main())
        """
        async with self._raw_client.proxy_image(
            url=url, book_id=book_id, source_id=source_id, decode_mode=decode_mode, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk
