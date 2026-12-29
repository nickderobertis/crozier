

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.page_context import PageContext
from ..types.table_detail_out import TableDetailOut
from ..types.table_list_out import TableListOut
from ..types.table_overview_started import TableOverviewStarted
from ..types.table_overview_state import TableOverviewState
from .raw_client import AsyncRawCompareTablesClient, RawCompareTablesClient


OMIT = typing.cast(typing.Any, ...)


class CompareTablesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCompareTablesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCompareTablesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCompareTablesClient
        """
        return self._raw_client

    def list_tables(self, *, category: str, request_options: typing.Optional[RequestOptions] = None) -> TableListOut:
        """
        Every table in one category, for the browse-by-subcategory picker.

        Parameters
        ----------
        category : str
            'ürün' or 'kampanya'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TableListOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.compare_tables.list_tables(
            category="category",
        )
        """
        _response = self._raw_client.list_tables(category=category, request_options=request_options)
        return _response.data

    def get_table(self, table_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TableDetailOut:
        """
        One table, shaped for `<ProducedTable />`.

        Column order is: a `Banka` column first (bank keys the frontend already
        knows how to render), then every column the table itself declared in the
        order the producer chose, then the two derived validity columns.

        The validity pair is split rather than shown as one range string because the
        two halves are read differently: the verdict is a `badge`, which
        `resolveTable` makes filterable, and the end date is a `date`, which it makes
        sortable. One combined column would be neither — and filtering by whether an
        offer is still live, and sorting by when it ends, are the two things this
        data is for.

        Parameters
        ----------
        table_id : str
            An id from GET /api/compare-tables.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TableDetailOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.compare_tables.get_table(
            table_id="table_id",
        )
        """
        _response = self._raw_client.get_table(table_id, request_options=request_options)
        return _response.data

    def get_overview(
        self,
        table_id: str,
        *,
        locale: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TableOverviewState:
        """
        The overview, or what is happening instead.

        Deliberately not "generate one if it is missing". Writing an overview needs
        the page as the browser sees it — an outline and a screenshot this endpoint
        has no way to produce — so the client asks here first and only pays for a
        capture when the answer is `missing`. A GET that quietly cost a
        vision-model call would also be a GET that is not safe to retry.

        `generating` is the reason this returns a wrapper instead of a 404. A model
        reading a screenshot takes a minute on a quiet host and several on a busy
        one, and a client that cannot tell "still working" from "nothing here" has
        to guess a timeout — which is either too short for the busy host or leaves
        a card spinning at a dead one.

        Parameters
        ----------
        table_id : str
            An id from GET /api/compare-tables.

        locale : typing.Optional[str]
            'tr' or 'en'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TableOverviewState
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.compare_tables.get_overview(
            table_id="table_id",
        )
        """
        _response = self._raw_client.get_overview(table_id, locale=locale, request_options=request_options)
        return _response.data

    def create_overview(
        self,
        table_id: str,
        *,
        locale: typing.Optional[str] = OMIT,
        page: typing.Optional[PageContext] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TableOverviewStarted:
        """
        Start writing the overview for one table. Poll the GET for the result.

        **Accepted, not written.** A generation takes 70-120 seconds, which is
        longer than the things between this and the browser are willing to hold a
        socket open -- the dev server's `/api` proxy cuts it at 30. So the work
        starts in a thread and the client polls the GET it already calls on
        arrival, which is the same row every later visitor will read.

        The table the agent reads is `get_table`'s own output, not the payload the
        caller sent: the browser supplies what it *saw* -- the outline and the
        screenshot -- and the figures come from the same function that rendered
        them, so nothing on the wire can talk the agent into summarising a table
        the server does not have.

        No authentication, like the rest of this router: the pool is public data.
        The cost of that is bounded by the cache, which answers every repeat for
        free, and by the single-flight lock, which collapses a stampede on one
        table into one call. If it ever needs a gate, it needs a rate limit rather
        than a login.

        Parameters
        ----------
        table_id : str
            An id from GET /api/compare-tables.

        locale : typing.Optional[str]
            'tr' or 'en'. Anything else is Turkish.

        page : typing.Optional[PageContext]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TableOverviewStarted
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.compare_tables.create_overview(
            table_id="table_id",
        )
        """
        _response = self._raw_client.create_overview(
            table_id, locale=locale, page=page, request_options=request_options
        )
        return _response.data


class AsyncCompareTablesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCompareTablesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCompareTablesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCompareTablesClient
        """
        return self._raw_client

    async def list_tables(
        self, *, category: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TableListOut:
        """
        Every table in one category, for the browse-by-subcategory picker.

        Parameters
        ----------
        category : str
            'ürün' or 'kampanya'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TableListOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.compare_tables.list_tables(
                category="category",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tables(category=category, request_options=request_options)
        return _response.data

    async def get_table(
        self, table_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TableDetailOut:
        """
        One table, shaped for `<ProducedTable />`.

        Column order is: a `Banka` column first (bank keys the frontend already
        knows how to render), then every column the table itself declared in the
        order the producer chose, then the two derived validity columns.

        The validity pair is split rather than shown as one range string because the
        two halves are read differently: the verdict is a `badge`, which
        `resolveTable` makes filterable, and the end date is a `date`, which it makes
        sortable. One combined column would be neither — and filtering by whether an
        offer is still live, and sorting by when it ends, are the two things this
        data is for.

        Parameters
        ----------
        table_id : str
            An id from GET /api/compare-tables.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TableDetailOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.compare_tables.get_table(
                table_id="table_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_table(table_id, request_options=request_options)
        return _response.data

    async def get_overview(
        self,
        table_id: str,
        *,
        locale: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TableOverviewState:
        """
        The overview, or what is happening instead.

        Deliberately not "generate one if it is missing". Writing an overview needs
        the page as the browser sees it — an outline and a screenshot this endpoint
        has no way to produce — so the client asks here first and only pays for a
        capture when the answer is `missing`. A GET that quietly cost a
        vision-model call would also be a GET that is not safe to retry.

        `generating` is the reason this returns a wrapper instead of a 404. A model
        reading a screenshot takes a minute on a quiet host and several on a busy
        one, and a client that cannot tell "still working" from "nothing here" has
        to guess a timeout — which is either too short for the busy host or leaves
        a card spinning at a dead one.

        Parameters
        ----------
        table_id : str
            An id from GET /api/compare-tables.

        locale : typing.Optional[str]
            'tr' or 'en'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TableOverviewState
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.compare_tables.get_overview(
                table_id="table_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_overview(table_id, locale=locale, request_options=request_options)
        return _response.data

    async def create_overview(
        self,
        table_id: str,
        *,
        locale: typing.Optional[str] = OMIT,
        page: typing.Optional[PageContext] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TableOverviewStarted:
        """
        Start writing the overview for one table. Poll the GET for the result.

        **Accepted, not written.** A generation takes 70-120 seconds, which is
        longer than the things between this and the browser are willing to hold a
        socket open -- the dev server's `/api` proxy cuts it at 30. So the work
        starts in a thread and the client polls the GET it already calls on
        arrival, which is the same row every later visitor will read.

        The table the agent reads is `get_table`'s own output, not the payload the
        caller sent: the browser supplies what it *saw* -- the outline and the
        screenshot -- and the figures come from the same function that rendered
        them, so nothing on the wire can talk the agent into summarising a table
        the server does not have.

        No authentication, like the rest of this router: the pool is public data.
        The cost of that is bounded by the cache, which answers every repeat for
        free, and by the single-flight lock, which collapses a stampede on one
        table into one call. If it ever needs a gate, it needs a rate limit rather
        than a login.

        Parameters
        ----------
        table_id : str
            An id from GET /api/compare-tables.

        locale : typing.Optional[str]
            'tr' or 'en'. Anything else is Turkish.

        page : typing.Optional[PageContext]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TableOverviewStarted
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.compare_tables.create_overview(
                table_id="table_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_overview(
            table_id, locale=locale, page=page, request_options=request_options
        )
        return _response.data
