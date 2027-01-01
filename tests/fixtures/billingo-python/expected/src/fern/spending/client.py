

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.category import Category
from ..types.currency import Currency
from ..types.date_type import DateType
from ..types.payment_method import PaymentMethod
from ..types.payment_status_spending import PaymentStatusSpending
from ..types.source import Source
from ..types.spending import Spending
from ..types.spending_list import SpendingList
from ..types.spending_payment_method import SpendingPaymentMethod
from .raw_client import AsyncRawSpendingClient, RawSpendingClient


OMIT = typing.cast(typing.Any, ...)


class SpendingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSpendingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSpendingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSpendingClient
        """
        return self._raw_client

    def spending_list(
        self,
        *,
        q: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        spending_date: typing.Optional[DateType] = None,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        payment_status: typing.Optional[PaymentStatusSpending] = None,
        spending_type: typing.Optional[Source] = None,
        categories: typing.Optional[Category] = None,
        currencies: typing.Optional[Currency] = None,
        payment_methods: typing.Optional[PaymentMethod] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpendingList:
        """
        Returns a list of your spending items, ordered by the due date.

        Parameters
        ----------
        q : typing.Optional[str]

        page : typing.Optional[int]

        per_page : typing.Optional[int]

        spending_date : typing.Optional[DateType]

        start_date : typing.Optional[str]

        end_date : typing.Optional[str]

        payment_status : typing.Optional[PaymentStatusSpending]

        spending_type : typing.Optional[Source]

        categories : typing.Optional[Category]

        currencies : typing.Optional[Currency]

        payment_methods : typing.Optional[PaymentMethod]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpendingList
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.spending.spending_list()
        """
        _response = self._raw_client.spending_list(
            q=q,
            page=page,
            per_page=per_page,
            spending_date=spending_date,
            start_date=start_date,
            end_date=end_date,
            payment_status=payment_status,
            spending_type=spending_type,
            categories=categories,
            currencies=currencies,
            payment_methods=payment_methods,
            request_options=request_options,
        )
        return _response.data

    def spending_save(
        self,
        *,
        currency: Currency,
        total_gross: float,
        total_gross_huf: float,
        total_vat_amount: float,
        total_vat_amount_huf: float,
        fulfillment_date: dt.date,
        category: Category,
        payment_method: SpendingPaymentMethod,
        conversion_rate: typing.Optional[float] = OMIT,
        paid_at: typing.Optional[dt.date] = OMIT,
        comment: typing.Optional[str] = OMIT,
        invoice_number: typing.Optional[str] = OMIT,
        invoice_date: typing.Optional[dt.date] = OMIT,
        due_date: typing.Optional[dt.date] = OMIT,
        partner_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Spending:
        """
        Parameters
        ----------
        currency : Currency

        total_gross : float

        total_gross_huf : float

        total_vat_amount : float

        total_vat_amount_huf : float

        fulfillment_date : dt.date

        category : Category

        payment_method : SpendingPaymentMethod

        conversion_rate : typing.Optional[float]

        paid_at : typing.Optional[dt.date]

        comment : typing.Optional[str]

        invoice_number : typing.Optional[str]

        invoice_date : typing.Optional[dt.date]

        due_date : typing.Optional[dt.date]

        partner_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Spending
            Success response.

        Examples
        --------
        import datetime

        from fern import Category, Currency, FernApi, SpendingPaymentMethod

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.spending.spending_save(
            currency=Currency.AED,
            total_gross=1.1,
            total_gross_huf=1.1,
            total_vat_amount=1.1,
            total_vat_amount_huf=1.1,
            fulfillment_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            category=Category.ADVERTISEMENT,
            payment_method=SpendingPaymentMethod.ARUHITEL,
        )
        """
        _response = self._raw_client.spending_save(
            currency=currency,
            total_gross=total_gross,
            total_gross_huf=total_gross_huf,
            total_vat_amount=total_vat_amount,
            total_vat_amount_huf=total_vat_amount_huf,
            fulfillment_date=fulfillment_date,
            category=category,
            payment_method=payment_method,
            conversion_rate=conversion_rate,
            paid_at=paid_at,
            comment=comment,
            invoice_number=invoice_number,
            invoice_date=invoice_date,
            due_date=due_date,
            partner_id=partner_id,
            request_options=request_options,
        )
        return _response.data

    def spending_show(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Spending:
        """
        Retrives the spending identified by the given ID in path.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Spending
            Success response.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.spending.spending_show(
            id=1,
        )
        """
        _response = self._raw_client.spending_show(id, request_options=request_options)
        return _response.data

    def spending_update(
        self,
        id: int,
        *,
        currency: Currency,
        total_gross: float,
        total_gross_huf: float,
        total_vat_amount: float,
        total_vat_amount_huf: float,
        fulfillment_date: dt.date,
        category: Category,
        payment_method: SpendingPaymentMethod,
        conversion_rate: typing.Optional[float] = OMIT,
        paid_at: typing.Optional[dt.date] = OMIT,
        comment: typing.Optional[str] = OMIT,
        invoice_number: typing.Optional[str] = OMIT,
        invoice_date: typing.Optional[dt.date] = OMIT,
        due_date: typing.Optional[dt.date] = OMIT,
        partner_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Spending:
        """
        Updates the spending item identified by the ID given in path.

        Parameters
        ----------
        id : int

        currency : Currency

        total_gross : float

        total_gross_huf : float

        total_vat_amount : float

        total_vat_amount_huf : float

        fulfillment_date : dt.date

        category : Category

        payment_method : SpendingPaymentMethod

        conversion_rate : typing.Optional[float]

        paid_at : typing.Optional[dt.date]

        comment : typing.Optional[str]

        invoice_number : typing.Optional[str]

        invoice_date : typing.Optional[dt.date]

        due_date : typing.Optional[dt.date]

        partner_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Spending
            Success response

        Examples
        --------
        import datetime

        from fern import Category, Currency, FernApi, SpendingPaymentMethod

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.spending.spending_update(
            id=1,
            currency=Currency.AED,
            total_gross=1.1,
            total_gross_huf=1.1,
            total_vat_amount=1.1,
            total_vat_amount_huf=1.1,
            fulfillment_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            category=Category.ADVERTISEMENT,
            payment_method=SpendingPaymentMethod.ARUHITEL,
        )
        """
        _response = self._raw_client.spending_update(
            id,
            currency=currency,
            total_gross=total_gross,
            total_gross_huf=total_gross_huf,
            total_vat_amount=total_vat_amount,
            total_vat_amount_huf=total_vat_amount_huf,
            fulfillment_date=fulfillment_date,
            category=category,
            payment_method=payment_method,
            conversion_rate=conversion_rate,
            paid_at=paid_at,
            comment=comment,
            invoice_number=invoice_number,
            invoice_date=invoice_date,
            due_date=due_date,
            partner_id=partner_id,
            request_options=request_options,
        )
        return _response.data

    def spending_delete(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes the spending identified by the ID given in path.

        Parameters
        ----------
        id : int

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
        )
        client.spending.spending_delete(
            id=1,
        )
        """
        _response = self._raw_client.spending_delete(id, request_options=request_options)
        return _response.data


class AsyncSpendingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSpendingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSpendingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSpendingClient
        """
        return self._raw_client

    async def spending_list(
        self,
        *,
        q: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        spending_date: typing.Optional[DateType] = None,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        payment_status: typing.Optional[PaymentStatusSpending] = None,
        spending_type: typing.Optional[Source] = None,
        categories: typing.Optional[Category] = None,
        currencies: typing.Optional[Currency] = None,
        payment_methods: typing.Optional[PaymentMethod] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpendingList:
        """
        Returns a list of your spending items, ordered by the due date.

        Parameters
        ----------
        q : typing.Optional[str]

        page : typing.Optional[int]

        per_page : typing.Optional[int]

        spending_date : typing.Optional[DateType]

        start_date : typing.Optional[str]

        end_date : typing.Optional[str]

        payment_status : typing.Optional[PaymentStatusSpending]

        spending_type : typing.Optional[Source]

        categories : typing.Optional[Category]

        currencies : typing.Optional[Currency]

        payment_methods : typing.Optional[PaymentMethod]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpendingList
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.spending.spending_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.spending_list(
            q=q,
            page=page,
            per_page=per_page,
            spending_date=spending_date,
            start_date=start_date,
            end_date=end_date,
            payment_status=payment_status,
            spending_type=spending_type,
            categories=categories,
            currencies=currencies,
            payment_methods=payment_methods,
            request_options=request_options,
        )
        return _response.data

    async def spending_save(
        self,
        *,
        currency: Currency,
        total_gross: float,
        total_gross_huf: float,
        total_vat_amount: float,
        total_vat_amount_huf: float,
        fulfillment_date: dt.date,
        category: Category,
        payment_method: SpendingPaymentMethod,
        conversion_rate: typing.Optional[float] = OMIT,
        paid_at: typing.Optional[dt.date] = OMIT,
        comment: typing.Optional[str] = OMIT,
        invoice_number: typing.Optional[str] = OMIT,
        invoice_date: typing.Optional[dt.date] = OMIT,
        due_date: typing.Optional[dt.date] = OMIT,
        partner_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Spending:
        """
        Parameters
        ----------
        currency : Currency

        total_gross : float

        total_gross_huf : float

        total_vat_amount : float

        total_vat_amount_huf : float

        fulfillment_date : dt.date

        category : Category

        payment_method : SpendingPaymentMethod

        conversion_rate : typing.Optional[float]

        paid_at : typing.Optional[dt.date]

        comment : typing.Optional[str]

        invoice_number : typing.Optional[str]

        invoice_date : typing.Optional[dt.date]

        due_date : typing.Optional[dt.date]

        partner_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Spending
            Success response.

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, Category, Currency, SpendingPaymentMethod

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.spending.spending_save(
                currency=Currency.AED,
                total_gross=1.1,
                total_gross_huf=1.1,
                total_vat_amount=1.1,
                total_vat_amount_huf=1.1,
                fulfillment_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                category=Category.ADVERTISEMENT,
                payment_method=SpendingPaymentMethod.ARUHITEL,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.spending_save(
            currency=currency,
            total_gross=total_gross,
            total_gross_huf=total_gross_huf,
            total_vat_amount=total_vat_amount,
            total_vat_amount_huf=total_vat_amount_huf,
            fulfillment_date=fulfillment_date,
            category=category,
            payment_method=payment_method,
            conversion_rate=conversion_rate,
            paid_at=paid_at,
            comment=comment,
            invoice_number=invoice_number,
            invoice_date=invoice_date,
            due_date=due_date,
            partner_id=partner_id,
            request_options=request_options,
        )
        return _response.data

    async def spending_show(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Spending:
        """
        Retrives the spending identified by the given ID in path.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Spending
            Success response.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.spending.spending_show(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.spending_show(id, request_options=request_options)
        return _response.data

    async def spending_update(
        self,
        id: int,
        *,
        currency: Currency,
        total_gross: float,
        total_gross_huf: float,
        total_vat_amount: float,
        total_vat_amount_huf: float,
        fulfillment_date: dt.date,
        category: Category,
        payment_method: SpendingPaymentMethod,
        conversion_rate: typing.Optional[float] = OMIT,
        paid_at: typing.Optional[dt.date] = OMIT,
        comment: typing.Optional[str] = OMIT,
        invoice_number: typing.Optional[str] = OMIT,
        invoice_date: typing.Optional[dt.date] = OMIT,
        due_date: typing.Optional[dt.date] = OMIT,
        partner_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Spending:
        """
        Updates the spending item identified by the ID given in path.

        Parameters
        ----------
        id : int

        currency : Currency

        total_gross : float

        total_gross_huf : float

        total_vat_amount : float

        total_vat_amount_huf : float

        fulfillment_date : dt.date

        category : Category

        payment_method : SpendingPaymentMethod

        conversion_rate : typing.Optional[float]

        paid_at : typing.Optional[dt.date]

        comment : typing.Optional[str]

        invoice_number : typing.Optional[str]

        invoice_date : typing.Optional[dt.date]

        due_date : typing.Optional[dt.date]

        partner_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Spending
            Success response

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, Category, Currency, SpendingPaymentMethod

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.spending.spending_update(
                id=1,
                currency=Currency.AED,
                total_gross=1.1,
                total_gross_huf=1.1,
                total_vat_amount=1.1,
                total_vat_amount_huf=1.1,
                fulfillment_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                category=Category.ADVERTISEMENT,
                payment_method=SpendingPaymentMethod.ARUHITEL,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.spending_update(
            id,
            currency=currency,
            total_gross=total_gross,
            total_gross_huf=total_gross_huf,
            total_vat_amount=total_vat_amount,
            total_vat_amount_huf=total_vat_amount_huf,
            fulfillment_date=fulfillment_date,
            category=category,
            payment_method=payment_method,
            conversion_rate=conversion_rate,
            paid_at=paid_at,
            comment=comment,
            invoice_number=invoice_number,
            invoice_date=invoice_date,
            due_date=due_date,
            partner_id=partner_id,
            request_options=request_options,
        )
        return _response.data

    async def spending_delete(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes the spending identified by the ID given in path.

        Parameters
        ----------
        id : int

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
        )


        async def main() -> None:
            await client.spending.spending_delete(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.spending_delete(id, request_options=request_options)
        return _response.data
