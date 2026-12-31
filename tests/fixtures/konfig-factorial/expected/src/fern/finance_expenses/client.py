

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.expense import Expense
from .raw_client import AsyncRawFinanceExpensesClient, RawFinanceExpensesClient


class FinanceExpensesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFinanceExpensesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFinanceExpensesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFinanceExpensesClient
        """
        return self._raw_client

    def get_expenses(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Expense]:
        """
        This endpoint allows you to retrieve expenses for a company

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Expense]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.finance_expenses.get_expenses()
        """
        _response = self._raw_client.get_expenses(request_options=request_options)
        return _response.data

    def get_an_expense(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Expense:
        """
        This endpoint allows you to retrieve an expense by id

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Expense
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.finance_expenses.get_an_expense(
            id=1,
        )
        """
        _response = self._raw_client.get_an_expense(id, request_options=request_options)
        return _response.data


class AsyncFinanceExpensesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFinanceExpensesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFinanceExpensesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFinanceExpensesClient
        """
        return self._raw_client

    async def get_expenses(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Expense]:
        """
        This endpoint allows you to retrieve expenses for a company

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Expense]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.finance_expenses.get_expenses()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_expenses(request_options=request_options)
        return _response.data

    async def get_an_expense(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Expense:
        """
        This endpoint allows you to retrieve an expense by id

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Expense
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.finance_expenses.get_an_expense(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_an_expense(id, request_options=request_options)
        return _response.data
