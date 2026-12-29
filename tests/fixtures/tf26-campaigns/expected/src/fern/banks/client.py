

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.bank_out import BankOut
from ..types.card_installment_quote_out import CardInstallmentQuoteOut
from ..types.family_out import FamilyOut
from ..types.finance_quote_out import FinanceQuoteOut
from ..types.mile_rate_out import MileRateOut
from ..types.product_out import ProductOut
from ..types.profit_share_quote_out import ProfitShareQuoteOut
from ..types.rate_out import RateOut
from .raw_client import AsyncRawBanksClient, RawBanksClient


class BanksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBanksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBanksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBanksClient
        """
        return self._raw_client

    def all_banks(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[BankOut]:
        """
        Every bank, what it publishes, and what is currently in maintenance.

        All ten are listed, including the two with no callable endpoint. A bank that
        publishes nothing is a legitimate answer with a reason in `notes`, not an
        omission.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BankOut]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.banks.all_banks()
        """
        _response = self._raw_client.all_banks(request_options=request_options)
        return _response.data

    def product_families(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[FamilyOut]:
        """
        The product families that make two banks comparable.

        Declared ahead of /{bank} so the literal path wins the match -- otherwise
        "families" is read as a bank name and every request 404s.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FamilyOut]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.banks.product_families()
        """
        _response = self._raw_client.product_families(request_options=request_options)
        return _response.data

    def one_bank(self, bank: str, *, request_options: typing.Optional[RequestOptions] = None) -> BankOut:
        """
        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BankOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.banks.one_bank(
            bank="bank",
        )
        """
        _response = self._raw_client.one_bank(bank, request_options=request_options)
        return _response.data

    def bank_products(
        self,
        bank: str,
        *,
        category: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ProductOut]:
        """
        A bank's own catalogue, as the bank publishes it.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        category : typing.Optional[str]
            finance | profit_share

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProductOut]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.banks.bank_products(
            bank="bank",
        )
        """
        _response = self._raw_client.bank_products(bank, category=category, request_options=request_options)
        return _response.data

    def bank_finance_quote(
        self,
        bank: str,
        *,
        product: str,
        amount: float,
        term: int,
        monthly_profit_rate: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FinanceQuoteOut:
        """
        A live financing quote, including the full payment schedule.

        The number is the bank's own. Nothing here recomputes an installment or
        fills a gap with a formula -- an endpoint that will not answer is reported
        as not answering.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        product : str
            A product code from /products.

        amount : float

        term : int
            Months.

        monthly_profit_rate : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinanceQuoteOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.banks.bank_finance_quote(
            bank="bank",
            product="product",
            amount=1.1,
            term=1,
        )
        """
        _response = self._raw_client.bank_finance_quote(
            bank,
            product=product,
            amount=amount,
            term=term,
            monthly_profit_rate=monthly_profit_rate,
            request_options=request_options,
        )
        return _response.data

    def bank_profit_share_quote(
        self,
        bank: str,
        *,
        product: str,
        amount: float,
        term: int,
        unit: typing.Optional[str] = None,
        currency: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProfitShareQuoteOut:
        """
        A live participation-account quote.

        Banks disagree about whether a product takes a term in days or months, so
        the response repeats the unit that actually answered rather than echoing
        the one that was asked for.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        product : str

        amount : float

        term : int

        unit : typing.Optional[str]

        currency : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfitShareQuoteOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.banks.bank_profit_share_quote(
            bank="bank",
            product="product",
            amount=1.1,
            term=1,
        )
        """
        _response = self._raw_client.bank_profit_share_quote(
            bank,
            product=product,
            amount=amount,
            term=term,
            unit=unit,
            currency=currency,
            request_options=request_options,
        )
        return _response.data

    def bank_rates(self, bank: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[RateOut]:
        """
        A bank's FX and gold table, with the timestamp it was quoted at.

        Cached for a few seconds, and only here. The board is a live page: it polls,
        and without this every tab refreshing would be its own request to the bank.
        Two of these boards are page reads and one bank fingerprints TLS, so the
        browser polls freely and the banks see one request per TTL.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RateOut]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.banks.bank_rates(
            bank="bank",
        )
        """
        _response = self._raw_client.bank_rates(bank, request_options=request_options)
        return _response.data

    def bank_card_quote(
        self,
        bank: str,
        *,
        card: str,
        amount: float,
        installments: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CardInstallmentQuoteOut:
        """
        An instalment plan for a credit-card purchase.

        Only two banks publish this (Kuveyt Türk, Vakıf). Kuveyt Türk's own card
        catalogue has a duplicate code -- `BP` names two different cards -- so a
        caller quoting `BP` gets whichever the catalogue lists first; this is a
        known gap in the bank's own data, not something resolved here.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        card : str
            A card code from GET /{bank}/products?category=card.

        amount : float

        installments : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CardInstallmentQuoteOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.banks.bank_card_quote(
            bank="bank",
            card="card",
            amount=1.1,
            installments=1,
        )
        """
        _response = self._raw_client.bank_card_quote(
            bank, card=card, amount=amount, installments=installments, request_options=request_options
        )
        return _response.data

    def bank_mile_rates(
        self, bank: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MileRateOut]:
        """
        Miles earned per lira, by card, tier and spending category.

        Kuveyt Türk is the only publisher, and its table is 567 rows -- every
        combination of card, membership tier and category. Filtering by card or
        category happens in the frontend rather than as query parameters here,
        which would need their own "list the valid values" endpoints to be usable.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MileRateOut]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.banks.bank_mile_rates(
            bank="bank",
        )
        """
        _response = self._raw_client.bank_mile_rates(bank, request_options=request_options)
        return _response.data


class AsyncBanksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBanksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBanksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBanksClient
        """
        return self._raw_client

    async def all_banks(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[BankOut]:
        """
        Every bank, what it publishes, and what is currently in maintenance.

        All ten are listed, including the two with no callable endpoint. A bank that
        publishes nothing is a legitimate answer with a reason in `notes`, not an
        omission.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BankOut]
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
            await client.banks.all_banks()


        asyncio.run(main())
        """
        _response = await self._raw_client.all_banks(request_options=request_options)
        return _response.data

    async def product_families(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FamilyOut]:
        """
        The product families that make two banks comparable.

        Declared ahead of /{bank} so the literal path wins the match -- otherwise
        "families" is read as a bank name and every request 404s.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FamilyOut]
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
            await client.banks.product_families()


        asyncio.run(main())
        """
        _response = await self._raw_client.product_families(request_options=request_options)
        return _response.data

    async def one_bank(self, bank: str, *, request_options: typing.Optional[RequestOptions] = None) -> BankOut:
        """
        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BankOut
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
            await client.banks.one_bank(
                bank="bank",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.one_bank(bank, request_options=request_options)
        return _response.data

    async def bank_products(
        self,
        bank: str,
        *,
        category: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ProductOut]:
        """
        A bank's own catalogue, as the bank publishes it.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        category : typing.Optional[str]
            finance | profit_share

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProductOut]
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
            await client.banks.bank_products(
                bank="bank",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bank_products(bank, category=category, request_options=request_options)
        return _response.data

    async def bank_finance_quote(
        self,
        bank: str,
        *,
        product: str,
        amount: float,
        term: int,
        monthly_profit_rate: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FinanceQuoteOut:
        """
        A live financing quote, including the full payment schedule.

        The number is the bank's own. Nothing here recomputes an installment or
        fills a gap with a formula -- an endpoint that will not answer is reported
        as not answering.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        product : str
            A product code from /products.

        amount : float

        term : int
            Months.

        monthly_profit_rate : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinanceQuoteOut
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
            await client.banks.bank_finance_quote(
                bank="bank",
                product="product",
                amount=1.1,
                term=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bank_finance_quote(
            bank,
            product=product,
            amount=amount,
            term=term,
            monthly_profit_rate=monthly_profit_rate,
            request_options=request_options,
        )
        return _response.data

    async def bank_profit_share_quote(
        self,
        bank: str,
        *,
        product: str,
        amount: float,
        term: int,
        unit: typing.Optional[str] = None,
        currency: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProfitShareQuoteOut:
        """
        A live participation-account quote.

        Banks disagree about whether a product takes a term in days or months, so
        the response repeats the unit that actually answered rather than echoing
        the one that was asked for.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        product : str

        amount : float

        term : int

        unit : typing.Optional[str]

        currency : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProfitShareQuoteOut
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
            await client.banks.bank_profit_share_quote(
                bank="bank",
                product="product",
                amount=1.1,
                term=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bank_profit_share_quote(
            bank,
            product=product,
            amount=amount,
            term=term,
            unit=unit,
            currency=currency,
            request_options=request_options,
        )
        return _response.data

    async def bank_rates(
        self, bank: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[RateOut]:
        """
        A bank's FX and gold table, with the timestamp it was quoted at.

        Cached for a few seconds, and only here. The board is a live page: it polls,
        and without this every tab refreshing would be its own request to the bank.
        Two of these boards are page reads and one bank fingerprints TLS, so the
        browser polls freely and the banks see one request per TTL.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RateOut]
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
            await client.banks.bank_rates(
                bank="bank",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bank_rates(bank, request_options=request_options)
        return _response.data

    async def bank_card_quote(
        self,
        bank: str,
        *,
        card: str,
        amount: float,
        installments: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CardInstallmentQuoteOut:
        """
        An instalment plan for a credit-card purchase.

        Only two banks publish this (Kuveyt Türk, Vakıf). Kuveyt Türk's own card
        catalogue has a duplicate code -- `BP` names two different cards -- so a
        caller quoting `BP` gets whichever the catalogue lists first; this is a
        known gap in the bank's own data, not something resolved here.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        card : str
            A card code from GET /{bank}/products?category=card.

        amount : float

        installments : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CardInstallmentQuoteOut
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
            await client.banks.bank_card_quote(
                bank="bank",
                card="card",
                amount=1.1,
                installments=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bank_card_quote(
            bank, card=card, amount=amount, installments=installments, request_options=request_options
        )
        return _response.data

    async def bank_mile_rates(
        self, bank: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MileRateOut]:
        """
        Miles earned per lira, by card, tier and spending category.

        Kuveyt Türk is the only publisher, and its table is 567 rows -- every
        combination of card, membership tier and category. Filtering by card or
        category happens in the frontend rather than as query parameters here,
        which would need their own "list the valid values" endpoints to be usable.

        Parameters
        ----------
        bank : str
            A bank key from GET /api/banks.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MileRateOut]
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
            await client.banks.bank_mile_rates(
                bank="bank",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bank_mile_rates(bank, request_options=request_options)
        return _response.data
