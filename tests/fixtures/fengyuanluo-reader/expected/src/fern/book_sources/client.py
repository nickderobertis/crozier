

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.book_source import BookSource
from ..types.book_source_list_response import BookSourceListResponse
from ..types.book_source_order import BookSourceOrder
from ..types.book_source_rule_review import BookSourceRuleReview
from ..types.book_source_summary import BookSourceSummary
from ..types.import_book_sources_result import ImportBookSourcesResult
from ..types.import_options import ImportOptions
from ..types.rule_object import RuleObject
from .raw_client import AsyncRawBookSourcesClient, RawBookSourcesClient
from .types.import_book_sources_request_payload import ImportBookSourcesRequestPayload


OMIT = typing.cast(typing.Any, ...)


class BookSourcesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBookSourcesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBookSourcesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBookSourcesClient
        """
        return self._raw_client

    def list_book_sources(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        keyword: typing.Optional[str] = None,
        group: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        enabled_explore: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BookSourceListResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        page_size : typing.Optional[int]

        keyword : typing.Optional[str]
            Matches source name, group, URL, or comment.

        group : typing.Optional[str]

        enabled : typing.Optional[bool]

        enabled_explore : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookSourceListResponse
            Book source page.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.book_sources.list_book_sources()
        """
        _response = self._raw_client.list_book_sources(
            page=page,
            page_size=page_size,
            keyword=keyword,
            group=group,
            enabled=enabled,
            enabled_explore=enabled_explore,
            request_options=request_options,
        )
        return _response.data

    def create_book_source(
        self,
        *,
        enabled_cookie_jar: bool,
        last_update_time: int,
        source_id: str,
        book_source_url: str,
        book_source_name: str,
        book_source_type: int,
        custom_order: int,
        enabled: bool,
        enabled_explore: bool,
        book_url_pattern: typing.Optional[str] = OMIT,
        js_lib: typing.Optional[str] = OMIT,
        event_listener: typing.Optional[bool] = OMIT,
        custom_button: typing.Optional[bool] = OMIT,
        concurrent_rate: typing.Optional[str] = OMIT,
        header: typing.Optional[str] = OMIT,
        login_url: typing.Optional[str] = OMIT,
        login_ui: typing.Optional[str] = OMIT,
        login_check_js: typing.Optional[str] = OMIT,
        cover_decode_js: typing.Optional[str] = OMIT,
        book_source_comment: typing.Optional[str] = OMIT,
        variable_comment: typing.Optional[str] = OMIT,
        explore_url: typing.Optional[str] = OMIT,
        explore_screen: typing.Optional[str] = OMIT,
        rule_explore: typing.Optional[RuleObject] = OMIT,
        search_url: typing.Optional[str] = OMIT,
        rule_search: typing.Optional[RuleObject] = OMIT,
        rule_book_info: typing.Optional[RuleObject] = OMIT,
        rule_toc: typing.Optional[RuleObject] = OMIT,
        rule_content: typing.Optional[RuleObject] = OMIT,
        rule_review: typing.Optional[BookSourceRuleReview] = OMIT,
        book_source_group: typing.Optional[str] = OMIT,
        respond_time: typing.Optional[int] = OMIT,
        weight: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BookSource:
        """
        Parameters
        ----------
        enabled_cookie_jar : bool

        last_update_time : int

        source_id : str

        book_source_url : str

        book_source_name : str

        book_source_type : int

        custom_order : int

        enabled : bool

        enabled_explore : bool

        book_url_pattern : typing.Optional[str]

        js_lib : typing.Optional[str]

        event_listener : typing.Optional[bool]

        custom_button : typing.Optional[bool]

        concurrent_rate : typing.Optional[str]

        header : typing.Optional[str]

        login_url : typing.Optional[str]

        login_ui : typing.Optional[str]

        login_check_js : typing.Optional[str]

        cover_decode_js : typing.Optional[str]

        book_source_comment : typing.Optional[str]

        variable_comment : typing.Optional[str]

        explore_url : typing.Optional[str]

        explore_screen : typing.Optional[str]

        rule_explore : typing.Optional[RuleObject]

        search_url : typing.Optional[str]

        rule_search : typing.Optional[RuleObject]

        rule_book_info : typing.Optional[RuleObject]

        rule_toc : typing.Optional[RuleObject]

        rule_content : typing.Optional[RuleObject]

        rule_review : typing.Optional[BookSourceRuleReview]

        book_source_group : typing.Optional[str]

        respond_time : typing.Optional[int]

        weight : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookSource
            Created book source.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.book_sources.create_book_source(
            source_id="src_minimal",
            book_source_url="https://example.test",
            book_source_name="Example Source",
            book_source_type=0,
            custom_order=0,
            enabled=True,
            enabled_explore=True,
            enabled_cookie_jar=True,
            last_update_time=0,
        )
        """
        _response = self._raw_client.create_book_source(
            enabled_cookie_jar=enabled_cookie_jar,
            last_update_time=last_update_time,
            source_id=source_id,
            book_source_url=book_source_url,
            book_source_name=book_source_name,
            book_source_type=book_source_type,
            custom_order=custom_order,
            enabled=enabled,
            enabled_explore=enabled_explore,
            book_url_pattern=book_url_pattern,
            js_lib=js_lib,
            event_listener=event_listener,
            custom_button=custom_button,
            concurrent_rate=concurrent_rate,
            header=header,
            login_url=login_url,
            login_ui=login_ui,
            login_check_js=login_check_js,
            cover_decode_js=cover_decode_js,
            book_source_comment=book_source_comment,
            variable_comment=variable_comment,
            explore_url=explore_url,
            explore_screen=explore_screen,
            rule_explore=rule_explore,
            search_url=search_url,
            rule_search=rule_search,
            rule_book_info=rule_book_info,
            rule_toc=rule_toc,
            rule_content=rule_content,
            rule_review=rule_review,
            book_source_group=book_source_group,
            respond_time=respond_time,
            weight=weight,
            request_options=request_options,
        )
        return _response.data

    def import_book_sources(
        self,
        *,
        payload: typing.Optional[ImportBookSourcesRequestPayload] = OMIT,
        remote_url: typing.Optional[str] = OMIT,
        options: typing.Optional[ImportOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ImportBookSourcesResult:
        """
        Parameters
        ----------
        payload : typing.Optional[ImportBookSourcesRequestPayload]
            Single BookSource object, BookSource array, or sourceUrls aggregate document.

        remote_url : typing.Optional[str]
            Remote http/https URL that returns a Legado book source array. May end with

        options : typing.Optional[ImportOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImportBookSourcesResult
            Import completed with itemized result.

        Examples
        --------
        from fern import BookSource, FernApi, ImportOptions, ImportOptionsUpdatePolicy

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.book_sources.import_book_sources(
            payload=[
                BookSource(
                    source_id="sourceId",
                    book_source_url="bookSourceUrl",
                    book_source_name="bookSourceName",
                    book_source_type=1,
                    custom_order=1,
                    enabled=True,
                    enabled_explore=True,
                    enabled_cookie_jar=True,
                    last_update_time=1000000,
                )
            ],
            options=ImportOptions(
                update_policy=ImportOptionsUpdatePolicy.LAST_UPDATE_TIME,
            ),
        )
        """
        _response = self._raw_client.import_book_sources(
            payload=payload, remote_url=remote_url, options=options, request_options=request_options
        )
        return _response.data

    def get_book_source(self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> BookSource:
        """
        Parameters
        ----------
        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookSource
            Book source.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.book_sources.get_book_source(
            source_id="sourceId",
        )
        """
        _response = self._raw_client.get_book_source(source_id, request_options=request_options)
        return _response.data

    def update_book_source(
        self,
        source_id_: str,
        *,
        enabled_cookie_jar: bool,
        last_update_time: int,
        source_id: str,
        book_source_url: str,
        book_source_name: str,
        book_source_type: int,
        custom_order: int,
        enabled: bool,
        enabled_explore: bool,
        book_url_pattern: typing.Optional[str] = OMIT,
        js_lib: typing.Optional[str] = OMIT,
        event_listener: typing.Optional[bool] = OMIT,
        custom_button: typing.Optional[bool] = OMIT,
        concurrent_rate: typing.Optional[str] = OMIT,
        header: typing.Optional[str] = OMIT,
        login_url: typing.Optional[str] = OMIT,
        login_ui: typing.Optional[str] = OMIT,
        login_check_js: typing.Optional[str] = OMIT,
        cover_decode_js: typing.Optional[str] = OMIT,
        book_source_comment: typing.Optional[str] = OMIT,
        variable_comment: typing.Optional[str] = OMIT,
        explore_url: typing.Optional[str] = OMIT,
        explore_screen: typing.Optional[str] = OMIT,
        rule_explore: typing.Optional[RuleObject] = OMIT,
        search_url: typing.Optional[str] = OMIT,
        rule_search: typing.Optional[RuleObject] = OMIT,
        rule_book_info: typing.Optional[RuleObject] = OMIT,
        rule_toc: typing.Optional[RuleObject] = OMIT,
        rule_content: typing.Optional[RuleObject] = OMIT,
        rule_review: typing.Optional[BookSourceRuleReview] = OMIT,
        book_source_group: typing.Optional[str] = OMIT,
        respond_time: typing.Optional[int] = OMIT,
        weight: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BookSource:
        """
        Parameters
        ----------
        source_id_ : str

        enabled_cookie_jar : bool

        last_update_time : int

        source_id : str

        book_source_url : str

        book_source_name : str

        book_source_type : int

        custom_order : int

        enabled : bool

        enabled_explore : bool

        book_url_pattern : typing.Optional[str]

        js_lib : typing.Optional[str]

        event_listener : typing.Optional[bool]

        custom_button : typing.Optional[bool]

        concurrent_rate : typing.Optional[str]

        header : typing.Optional[str]

        login_url : typing.Optional[str]

        login_ui : typing.Optional[str]

        login_check_js : typing.Optional[str]

        cover_decode_js : typing.Optional[str]

        book_source_comment : typing.Optional[str]

        variable_comment : typing.Optional[str]

        explore_url : typing.Optional[str]

        explore_screen : typing.Optional[str]

        rule_explore : typing.Optional[RuleObject]

        search_url : typing.Optional[str]

        rule_search : typing.Optional[RuleObject]

        rule_book_info : typing.Optional[RuleObject]

        rule_toc : typing.Optional[RuleObject]

        rule_content : typing.Optional[RuleObject]

        rule_review : typing.Optional[BookSourceRuleReview]

        book_source_group : typing.Optional[str]

        respond_time : typing.Optional[int]

        weight : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookSource
            Updated book source.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.book_sources.update_book_source(
            source_id_="sourceId",
            source_id="sourceId",
            book_source_url="bookSourceUrl",
            book_source_name="bookSourceName",
            book_source_type=1,
            custom_order=1,
            enabled=True,
            enabled_explore=True,
            enabled_cookie_jar=True,
            last_update_time=1000000,
        )
        """
        _response = self._raw_client.update_book_source(
            source_id_,
            enabled_cookie_jar=enabled_cookie_jar,
            last_update_time=last_update_time,
            source_id=source_id,
            book_source_url=book_source_url,
            book_source_name=book_source_name,
            book_source_type=book_source_type,
            custom_order=custom_order,
            enabled=enabled,
            enabled_explore=enabled_explore,
            book_url_pattern=book_url_pattern,
            js_lib=js_lib,
            event_listener=event_listener,
            custom_button=custom_button,
            concurrent_rate=concurrent_rate,
            header=header,
            login_url=login_url,
            login_ui=login_ui,
            login_check_js=login_check_js,
            cover_decode_js=cover_decode_js,
            book_source_comment=book_source_comment,
            variable_comment=variable_comment,
            explore_url=explore_url,
            explore_screen=explore_screen,
            rule_explore=rule_explore,
            search_url=search_url,
            rule_search=rule_search,
            rule_book_info=rule_book_info,
            rule_toc=rule_toc,
            rule_content=rule_content,
            rule_review=rule_review,
            book_source_group=book_source_group,
            respond_time=respond_time,
            weight=weight,
            request_options=request_options,
        )
        return _response.data

    def delete_book_source(self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        source_id : str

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
        client.book_sources.delete_book_source(
            source_id="sourceId",
        )
        """
        _response = self._raw_client.delete_book_source(source_id, request_options=request_options)
        return _response.data

    def update_book_source_enabled(
        self, source_id: str, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> BookSourceSummary:
        """
        Parameters
        ----------
        source_id : str

        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookSourceSummary
            Updated source summary.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.book_sources.update_book_source_enabled(
            source_id="sourceId",
            enabled=True,
        )
        """
        _response = self._raw_client.update_book_source_enabled(
            source_id, enabled=enabled, request_options=request_options
        )
        return _response.data

    def update_book_source_explore_enabled(
        self, source_id: str, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> BookSourceSummary:
        """
        Parameters
        ----------
        source_id : str

        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookSourceSummary
            Updated source summary.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.book_sources.update_book_source_explore_enabled(
            source_id="sourceId",
            enabled=True,
        )
        """
        _response = self._raw_client.update_book_source_explore_enabled(
            source_id, enabled=enabled, request_options=request_options
        )
        return _response.data

    def reorder_book_sources(
        self, *, orders: typing.Sequence[BookSourceOrder], request_options: typing.Optional[RequestOptions] = None
    ) -> BookSourceListResponse:
        """
        Parameters
        ----------
        orders : typing.Sequence[BookSourceOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookSourceListResponse
            Reordered sources.

        Examples
        --------
        from fern import BookSourceOrder, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.book_sources.reorder_book_sources(
            orders=[
                BookSourceOrder(
                    source_id="sourceId",
                    custom_order=1,
                )
            ],
        )
        """
        _response = self._raw_client.reorder_book_sources(orders=orders, request_options=request_options)
        return _response.data


class AsyncBookSourcesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBookSourcesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBookSourcesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBookSourcesClient
        """
        return self._raw_client

    async def list_book_sources(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        keyword: typing.Optional[str] = None,
        group: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        enabled_explore: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BookSourceListResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        page_size : typing.Optional[int]

        keyword : typing.Optional[str]
            Matches source name, group, URL, or comment.

        group : typing.Optional[str]

        enabled : typing.Optional[bool]

        enabled_explore : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookSourceListResponse
            Book source page.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.book_sources.list_book_sources()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_book_sources(
            page=page,
            page_size=page_size,
            keyword=keyword,
            group=group,
            enabled=enabled,
            enabled_explore=enabled_explore,
            request_options=request_options,
        )
        return _response.data

    async def create_book_source(
        self,
        *,
        enabled_cookie_jar: bool,
        last_update_time: int,
        source_id: str,
        book_source_url: str,
        book_source_name: str,
        book_source_type: int,
        custom_order: int,
        enabled: bool,
        enabled_explore: bool,
        book_url_pattern: typing.Optional[str] = OMIT,
        js_lib: typing.Optional[str] = OMIT,
        event_listener: typing.Optional[bool] = OMIT,
        custom_button: typing.Optional[bool] = OMIT,
        concurrent_rate: typing.Optional[str] = OMIT,
        header: typing.Optional[str] = OMIT,
        login_url: typing.Optional[str] = OMIT,
        login_ui: typing.Optional[str] = OMIT,
        login_check_js: typing.Optional[str] = OMIT,
        cover_decode_js: typing.Optional[str] = OMIT,
        book_source_comment: typing.Optional[str] = OMIT,
        variable_comment: typing.Optional[str] = OMIT,
        explore_url: typing.Optional[str] = OMIT,
        explore_screen: typing.Optional[str] = OMIT,
        rule_explore: typing.Optional[RuleObject] = OMIT,
        search_url: typing.Optional[str] = OMIT,
        rule_search: typing.Optional[RuleObject] = OMIT,
        rule_book_info: typing.Optional[RuleObject] = OMIT,
        rule_toc: typing.Optional[RuleObject] = OMIT,
        rule_content: typing.Optional[RuleObject] = OMIT,
        rule_review: typing.Optional[BookSourceRuleReview] = OMIT,
        book_source_group: typing.Optional[str] = OMIT,
        respond_time: typing.Optional[int] = OMIT,
        weight: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BookSource:
        """
        Parameters
        ----------
        enabled_cookie_jar : bool

        last_update_time : int

        source_id : str

        book_source_url : str

        book_source_name : str

        book_source_type : int

        custom_order : int

        enabled : bool

        enabled_explore : bool

        book_url_pattern : typing.Optional[str]

        js_lib : typing.Optional[str]

        event_listener : typing.Optional[bool]

        custom_button : typing.Optional[bool]

        concurrent_rate : typing.Optional[str]

        header : typing.Optional[str]

        login_url : typing.Optional[str]

        login_ui : typing.Optional[str]

        login_check_js : typing.Optional[str]

        cover_decode_js : typing.Optional[str]

        book_source_comment : typing.Optional[str]

        variable_comment : typing.Optional[str]

        explore_url : typing.Optional[str]

        explore_screen : typing.Optional[str]

        rule_explore : typing.Optional[RuleObject]

        search_url : typing.Optional[str]

        rule_search : typing.Optional[RuleObject]

        rule_book_info : typing.Optional[RuleObject]

        rule_toc : typing.Optional[RuleObject]

        rule_content : typing.Optional[RuleObject]

        rule_review : typing.Optional[BookSourceRuleReview]

        book_source_group : typing.Optional[str]

        respond_time : typing.Optional[int]

        weight : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookSource
            Created book source.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.book_sources.create_book_source(
                source_id="src_minimal",
                book_source_url="https://example.test",
                book_source_name="Example Source",
                book_source_type=0,
                custom_order=0,
                enabled=True,
                enabled_explore=True,
                enabled_cookie_jar=True,
                last_update_time=0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_book_source(
            enabled_cookie_jar=enabled_cookie_jar,
            last_update_time=last_update_time,
            source_id=source_id,
            book_source_url=book_source_url,
            book_source_name=book_source_name,
            book_source_type=book_source_type,
            custom_order=custom_order,
            enabled=enabled,
            enabled_explore=enabled_explore,
            book_url_pattern=book_url_pattern,
            js_lib=js_lib,
            event_listener=event_listener,
            custom_button=custom_button,
            concurrent_rate=concurrent_rate,
            header=header,
            login_url=login_url,
            login_ui=login_ui,
            login_check_js=login_check_js,
            cover_decode_js=cover_decode_js,
            book_source_comment=book_source_comment,
            variable_comment=variable_comment,
            explore_url=explore_url,
            explore_screen=explore_screen,
            rule_explore=rule_explore,
            search_url=search_url,
            rule_search=rule_search,
            rule_book_info=rule_book_info,
            rule_toc=rule_toc,
            rule_content=rule_content,
            rule_review=rule_review,
            book_source_group=book_source_group,
            respond_time=respond_time,
            weight=weight,
            request_options=request_options,
        )
        return _response.data

    async def import_book_sources(
        self,
        *,
        payload: typing.Optional[ImportBookSourcesRequestPayload] = OMIT,
        remote_url: typing.Optional[str] = OMIT,
        options: typing.Optional[ImportOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ImportBookSourcesResult:
        """
        Parameters
        ----------
        payload : typing.Optional[ImportBookSourcesRequestPayload]
            Single BookSource object, BookSource array, or sourceUrls aggregate document.

        remote_url : typing.Optional[str]
            Remote http/https URL that returns a Legado book source array. May end with

        options : typing.Optional[ImportOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImportBookSourcesResult
            Import completed with itemized result.

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            BookSource,
            ImportOptions,
            ImportOptionsUpdatePolicy,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.book_sources.import_book_sources(
                payload=[
                    BookSource(
                        source_id="sourceId",
                        book_source_url="bookSourceUrl",
                        book_source_name="bookSourceName",
                        book_source_type=1,
                        custom_order=1,
                        enabled=True,
                        enabled_explore=True,
                        enabled_cookie_jar=True,
                        last_update_time=1000000,
                    )
                ],
                options=ImportOptions(
                    update_policy=ImportOptionsUpdatePolicy.LAST_UPDATE_TIME,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.import_book_sources(
            payload=payload, remote_url=remote_url, options=options, request_options=request_options
        )
        return _response.data

    async def get_book_source(
        self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BookSource:
        """
        Parameters
        ----------
        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookSource
            Book source.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.book_sources.get_book_source(
                source_id="sourceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_book_source(source_id, request_options=request_options)
        return _response.data

    async def update_book_source(
        self,
        source_id_: str,
        *,
        enabled_cookie_jar: bool,
        last_update_time: int,
        source_id: str,
        book_source_url: str,
        book_source_name: str,
        book_source_type: int,
        custom_order: int,
        enabled: bool,
        enabled_explore: bool,
        book_url_pattern: typing.Optional[str] = OMIT,
        js_lib: typing.Optional[str] = OMIT,
        event_listener: typing.Optional[bool] = OMIT,
        custom_button: typing.Optional[bool] = OMIT,
        concurrent_rate: typing.Optional[str] = OMIT,
        header: typing.Optional[str] = OMIT,
        login_url: typing.Optional[str] = OMIT,
        login_ui: typing.Optional[str] = OMIT,
        login_check_js: typing.Optional[str] = OMIT,
        cover_decode_js: typing.Optional[str] = OMIT,
        book_source_comment: typing.Optional[str] = OMIT,
        variable_comment: typing.Optional[str] = OMIT,
        explore_url: typing.Optional[str] = OMIT,
        explore_screen: typing.Optional[str] = OMIT,
        rule_explore: typing.Optional[RuleObject] = OMIT,
        search_url: typing.Optional[str] = OMIT,
        rule_search: typing.Optional[RuleObject] = OMIT,
        rule_book_info: typing.Optional[RuleObject] = OMIT,
        rule_toc: typing.Optional[RuleObject] = OMIT,
        rule_content: typing.Optional[RuleObject] = OMIT,
        rule_review: typing.Optional[BookSourceRuleReview] = OMIT,
        book_source_group: typing.Optional[str] = OMIT,
        respond_time: typing.Optional[int] = OMIT,
        weight: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BookSource:
        """
        Parameters
        ----------
        source_id_ : str

        enabled_cookie_jar : bool

        last_update_time : int

        source_id : str

        book_source_url : str

        book_source_name : str

        book_source_type : int

        custom_order : int

        enabled : bool

        enabled_explore : bool

        book_url_pattern : typing.Optional[str]

        js_lib : typing.Optional[str]

        event_listener : typing.Optional[bool]

        custom_button : typing.Optional[bool]

        concurrent_rate : typing.Optional[str]

        header : typing.Optional[str]

        login_url : typing.Optional[str]

        login_ui : typing.Optional[str]

        login_check_js : typing.Optional[str]

        cover_decode_js : typing.Optional[str]

        book_source_comment : typing.Optional[str]

        variable_comment : typing.Optional[str]

        explore_url : typing.Optional[str]

        explore_screen : typing.Optional[str]

        rule_explore : typing.Optional[RuleObject]

        search_url : typing.Optional[str]

        rule_search : typing.Optional[RuleObject]

        rule_book_info : typing.Optional[RuleObject]

        rule_toc : typing.Optional[RuleObject]

        rule_content : typing.Optional[RuleObject]

        rule_review : typing.Optional[BookSourceRuleReview]

        book_source_group : typing.Optional[str]

        respond_time : typing.Optional[int]

        weight : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookSource
            Updated book source.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.book_sources.update_book_source(
                source_id_="sourceId",
                source_id="sourceId",
                book_source_url="bookSourceUrl",
                book_source_name="bookSourceName",
                book_source_type=1,
                custom_order=1,
                enabled=True,
                enabled_explore=True,
                enabled_cookie_jar=True,
                last_update_time=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_book_source(
            source_id_,
            enabled_cookie_jar=enabled_cookie_jar,
            last_update_time=last_update_time,
            source_id=source_id,
            book_source_url=book_source_url,
            book_source_name=book_source_name,
            book_source_type=book_source_type,
            custom_order=custom_order,
            enabled=enabled,
            enabled_explore=enabled_explore,
            book_url_pattern=book_url_pattern,
            js_lib=js_lib,
            event_listener=event_listener,
            custom_button=custom_button,
            concurrent_rate=concurrent_rate,
            header=header,
            login_url=login_url,
            login_ui=login_ui,
            login_check_js=login_check_js,
            cover_decode_js=cover_decode_js,
            book_source_comment=book_source_comment,
            variable_comment=variable_comment,
            explore_url=explore_url,
            explore_screen=explore_screen,
            rule_explore=rule_explore,
            search_url=search_url,
            rule_search=rule_search,
            rule_book_info=rule_book_info,
            rule_toc=rule_toc,
            rule_content=rule_content,
            rule_review=rule_review,
            book_source_group=book_source_group,
            respond_time=respond_time,
            weight=weight,
            request_options=request_options,
        )
        return _response.data

    async def delete_book_source(
        self, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        source_id : str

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
            await client.book_sources.delete_book_source(
                source_id="sourceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_book_source(source_id, request_options=request_options)
        return _response.data

    async def update_book_source_enabled(
        self, source_id: str, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> BookSourceSummary:
        """
        Parameters
        ----------
        source_id : str

        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookSourceSummary
            Updated source summary.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.book_sources.update_book_source_enabled(
                source_id="sourceId",
                enabled=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_book_source_enabled(
            source_id, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def update_book_source_explore_enabled(
        self, source_id: str, *, enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> BookSourceSummary:
        """
        Parameters
        ----------
        source_id : str

        enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookSourceSummary
            Updated source summary.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.book_sources.update_book_source_explore_enabled(
                source_id="sourceId",
                enabled=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_book_source_explore_enabled(
            source_id, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def reorder_book_sources(
        self, *, orders: typing.Sequence[BookSourceOrder], request_options: typing.Optional[RequestOptions] = None
    ) -> BookSourceListResponse:
        """
        Parameters
        ----------
        orders : typing.Sequence[BookSourceOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BookSourceListResponse
            Reordered sources.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, BookSourceOrder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.book_sources.reorder_book_sources(
                orders=[
                    BookSourceOrder(
                        source_id="sourceId",
                        custom_order=1,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reorder_book_sources(orders=orders, request_options=request_options)
        return _response.data
