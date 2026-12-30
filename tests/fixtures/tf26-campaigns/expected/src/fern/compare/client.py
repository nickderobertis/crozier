

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.comparison_out import ComparisonOut
from ..types.constraints_out import ConstraintsOut
from ..types.live_overview_state import LiveOverviewState
from ..types.page_context import PageContext
from .raw_client import AsyncRawCompareClient, RawCompareClient


OMIT = typing.cast(typing.Any, ...)


class CompareClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCompareClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCompareClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCompareClient
        """
        return self._raw_client

    def finance(
        self,
        *,
        family: str,
        amount: float,
        term: int,
        monthly_profit_rate: typing.Optional[float] = None,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ComparisonOut:
        """
        One financing product at every bank that sells it.

        Payment schedules are omitted -- ten full schedules would be megabytes of
        rows nobody reads in a ranking. Fetch one from /api/banks/{bank}/finance.

        Parameters
        ----------
        family : str
            A family key from /api/banks/families.

        amount : float

        term : int
            Months.

        monthly_profit_rate : typing.Optional[float]
            Optional customer-supplied monthly profit-rate scenario, as a percentage.

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComparisonOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.compare.finance(
            family="family",
            amount=1.1,
            term=1,
        )
        """
        _response = self._raw_client.finance(
            family=family,
            amount=amount,
            term=term,
            monthly_profit_rate=monthly_profit_rate,
            banks=banks,
            request_options=request_options,
        )
        return _response.data

    def profit_share(
        self,
        *,
        amount: float,
        term: int,
        family: typing.Optional[str] = None,
        unit: typing.Optional[str] = None,
        currency: typing.Optional[str] = None,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ComparisonOut:
        """
        One participation account at every bank that sells it.

        Parameters
        ----------
        amount : float

        term : int

        family : typing.Optional[str]

        unit : typing.Optional[str]

        currency : typing.Optional[str]

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComparisonOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.compare.profit_share(
            amount=1.1,
            term=1,
        )
        """
        _response = self._raw_client.profit_share(
            amount=amount,
            term=term,
            family=family,
            unit=unit,
            currency=currency,
            banks=banks,
            request_options=request_options,
        )
        return _response.data

    def exchange(
        self,
        *,
        source: str,
        target: str,
        amount: float,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ComparisonOut:
        """
        The same conversion at every bank that converts.

        Each result carries `derived`. False means the bank converted it itself;
        True means we multiplied the bank's own quoted rate, which is the single
        agreed exception to "never compute a number ourselves". The UI must label
        a derived figure -- it is our arithmetic, not the bank's answer.

        Parameters
        ----------
        source : str

        target : str

        amount : float

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComparisonOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.compare.exchange(
            source="source",
            target="target",
            amount=1.1,
        )
        """
        _response = self._raw_client.exchange(
            source=source, target=target, amount=amount, banks=banks, request_options=request_options
        )
        return _response.data

    def card(
        self,
        *,
        amount: float,
        installments: int,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ComparisonOut:
        """
        Every card at every bank that publishes a card calculator, ranked.

        Cards have no cross-bank family: each bank sells its own catalogue under
        its own names, so this quotes every card every in-scope bank publishes
        rather than one named product. A bank that states only a rate and no
        instalment sinks to the bottom of the ranking rather than winning it.

        Parameters
        ----------
        amount : float

        installments : int

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComparisonOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.compare.card(
            amount=1.1,
            installments=1,
        )
        """
        _response = self._raw_client.card(
            amount=amount, installments=installments, banks=banks, request_options=request_options
        )
        return _response.data

    def constraints(
        self,
        *,
        family: str,
        category: typing.Optional[str] = None,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConstraintsOut:
        """
        What the selected banks will accept, before anyone is asked.

        Read from the catalogues, which the provider layer caches, so a form can
        call this on every change without touching a bank endpoint each time.

        The value is `intersection`: Dünya's konut product stops at 84 months while
        the other five reach 120, so a run including Dünya can only ask for 84.
        Showing that as a ceiling -- with the bank that set it -- beats letting
        someone submit 360 and watch every bank decline.

        Parameters
        ----------
        family : str
            A family key from GET /api/banks/families.

        category : typing.Optional[str]

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConstraintsOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.compare.constraints(
            family="family",
        )
        """
        _response = self._raw_client.constraints(
            family=family, category=category, banks=banks, request_options=request_options
        )
        return _response.data

    def get_live_overview(
        self,
        *,
        digest: str,
        locale: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LiveOverviewState:
        """
        Poll for an overview that is being written.

        Deliberately never generates, for the reason the pool's GET does not either:
        a GET that costs a model call is not safe to retry, and this one is called
        on a timer.

        `missing` is the failure signal. A digest that is neither cached nor running
        was either never asked for or was asked for and did not survive its
        generation -- and the client, which posted before it started polling, is the
        one that can tell those apart.

        Parameters
        ----------
        digest : str
            The digest returned by POST /api/compare/overview.

        locale : typing.Optional[str]
            'tr' or 'en'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LiveOverviewState
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.compare.get_live_overview(
            digest="digest",
        )
        """
        _response = self._raw_client.get_live_overview(digest=digest, locale=locale, request_options=request_options)
        return _response.data

    def create_live_overview(
        self,
        *,
        locale: typing.Optional[str] = OMIT,
        page: typing.Optional[PageContext] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LiveOverviewState:
        """
        Read whatever `/compare` is showing and say what it shows.

        **One call does both jobs.** The pool's equivalent is a GET to check and a
        POST to start, because there the client already knows the key -- the table
        id is in the URL it navigated to. Here the key is a hash of the page, and
        having the browser compute it would mean a SHA-256 over the same bytes in
        two languages agreeing forever; when that drifts it fails silently and looks
        like an overview that never arrives. So the client posts the page, the
        server hashes it, and the answer is either the finished overview or the
        digest to poll with.

        That makes this POST safe to repeat: the digest is the content, so asking
        twice for the same board serves the cache the second time, and a
        five-minute refresh over a board that has not moved costs nothing at all.

        No authentication, like the rest of this router. The cost is bounded by the
        digest cache, by the single-flight lock, and by the process-wide generation
        cap this shares with the pool.

        Parameters
        ----------
        locale : typing.Optional[str]
            'tr' or 'en'. Anything else is Turkish.

        page : typing.Optional[PageContext]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LiveOverviewState
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.compare.create_live_overview()
        """
        _response = self._raw_client.create_live_overview(locale=locale, page=page, request_options=request_options)
        return _response.data


class AsyncCompareClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCompareClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCompareClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCompareClient
        """
        return self._raw_client

    async def finance(
        self,
        *,
        family: str,
        amount: float,
        term: int,
        monthly_profit_rate: typing.Optional[float] = None,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ComparisonOut:
        """
        One financing product at every bank that sells it.

        Payment schedules are omitted -- ten full schedules would be megabytes of
        rows nobody reads in a ranking. Fetch one from /api/banks/{bank}/finance.

        Parameters
        ----------
        family : str
            A family key from /api/banks/families.

        amount : float

        term : int
            Months.

        monthly_profit_rate : typing.Optional[float]
            Optional customer-supplied monthly profit-rate scenario, as a percentage.

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComparisonOut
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
            await client.compare.finance(
                family="family",
                amount=1.1,
                term=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.finance(
            family=family,
            amount=amount,
            term=term,
            monthly_profit_rate=monthly_profit_rate,
            banks=banks,
            request_options=request_options,
        )
        return _response.data

    async def profit_share(
        self,
        *,
        amount: float,
        term: int,
        family: typing.Optional[str] = None,
        unit: typing.Optional[str] = None,
        currency: typing.Optional[str] = None,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ComparisonOut:
        """
        One participation account at every bank that sells it.

        Parameters
        ----------
        amount : float

        term : int

        family : typing.Optional[str]

        unit : typing.Optional[str]

        currency : typing.Optional[str]

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComparisonOut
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
            await client.compare.profit_share(
                amount=1.1,
                term=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.profit_share(
            amount=amount,
            term=term,
            family=family,
            unit=unit,
            currency=currency,
            banks=banks,
            request_options=request_options,
        )
        return _response.data

    async def exchange(
        self,
        *,
        source: str,
        target: str,
        amount: float,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ComparisonOut:
        """
        The same conversion at every bank that converts.

        Each result carries `derived`. False means the bank converted it itself;
        True means we multiplied the bank's own quoted rate, which is the single
        agreed exception to "never compute a number ourselves". The UI must label
        a derived figure -- it is our arithmetic, not the bank's answer.

        Parameters
        ----------
        source : str

        target : str

        amount : float

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComparisonOut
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
            await client.compare.exchange(
                source="source",
                target="target",
                amount=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.exchange(
            source=source, target=target, amount=amount, banks=banks, request_options=request_options
        )
        return _response.data

    async def card(
        self,
        *,
        amount: float,
        installments: int,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ComparisonOut:
        """
        Every card at every bank that publishes a card calculator, ranked.

        Cards have no cross-bank family: each bank sells its own catalogue under
        its own names, so this quotes every card every in-scope bank publishes
        rather than one named product. A bank that states only a rate and no
        instalment sinks to the bottom of the ranking rather than winning it.

        Parameters
        ----------
        amount : float

        installments : int

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComparisonOut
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
            await client.compare.card(
                amount=1.1,
                installments=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.card(
            amount=amount, installments=installments, banks=banks, request_options=request_options
        )
        return _response.data

    async def constraints(
        self,
        *,
        family: str,
        category: typing.Optional[str] = None,
        banks: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConstraintsOut:
        """
        What the selected banks will accept, before anyone is asked.

        Read from the catalogues, which the provider layer caches, so a form can
        call this on every change without touching a bank endpoint each time.

        The value is `intersection`: Dünya's konut product stops at 84 months while
        the other five reach 120, so a run including Dünya can only ask for 84.
        Showing that as a ceiling -- with the bank that set it -- beats letting
        someone submit 360 and watch every bank decline.

        Parameters
        ----------
        family : str
            A family key from GET /api/banks/families.

        category : typing.Optional[str]

        banks : typing.Optional[typing.Sequence[str]]
            Limit to these banks. Omitted, every bank that sells it is asked.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConstraintsOut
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
            await client.compare.constraints(
                family="family",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.constraints(
            family=family, category=category, banks=banks, request_options=request_options
        )
        return _response.data

    async def get_live_overview(
        self,
        *,
        digest: str,
        locale: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LiveOverviewState:
        """
        Poll for an overview that is being written.

        Deliberately never generates, for the reason the pool's GET does not either:
        a GET that costs a model call is not safe to retry, and this one is called
        on a timer.

        `missing` is the failure signal. A digest that is neither cached nor running
        was either never asked for or was asked for and did not survive its
        generation -- and the client, which posted before it started polling, is the
        one that can tell those apart.

        Parameters
        ----------
        digest : str
            The digest returned by POST /api/compare/overview.

        locale : typing.Optional[str]
            'tr' or 'en'.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LiveOverviewState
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
            await client.compare.get_live_overview(
                digest="digest",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_live_overview(
            digest=digest, locale=locale, request_options=request_options
        )
        return _response.data

    async def create_live_overview(
        self,
        *,
        locale: typing.Optional[str] = OMIT,
        page: typing.Optional[PageContext] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LiveOverviewState:
        """
        Read whatever `/compare` is showing and say what it shows.

        **One call does both jobs.** The pool's equivalent is a GET to check and a
        POST to start, because there the client already knows the key -- the table
        id is in the URL it navigated to. Here the key is a hash of the page, and
        having the browser compute it would mean a SHA-256 over the same bytes in
        two languages agreeing forever; when that drifts it fails silently and looks
        like an overview that never arrives. So the client posts the page, the
        server hashes it, and the answer is either the finished overview or the
        digest to poll with.

        That makes this POST safe to repeat: the digest is the content, so asking
        twice for the same board serves the cache the second time, and a
        five-minute refresh over a board that has not moved costs nothing at all.

        No authentication, like the rest of this router. The cost is bounded by the
        digest cache, by the single-flight lock, and by the process-wide generation
        cap this shares with the pool.

        Parameters
        ----------
        locale : typing.Optional[str]
            'tr' or 'en'. Anything else is Turkish.

        page : typing.Optional[PageContext]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LiveOverviewState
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
            await client.compare.create_live_overview()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_live_overview(
            locale=locale, page=page, request_options=request_options
        )
        return _response.data
