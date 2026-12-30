

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.transaction import Transaction
from ..types.transaction_transaction_type import TransactionTransactionType
from .raw_client import AsyncRawTransactionsClient, RawTransactionsClient
from .types.get_items_id_transactions_request_status import GetItemsIdTransactionsRequestStatus
from .types.get_items_id_transactions_response import GetItemsIdTransactionsResponse


OMIT = typing.cast(typing.Any, ...)


class TransactionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTransactionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTransactionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTransactionsClient
        """
        return self._raw_client

    def get_all_transactions_for_an_item(
        self,
        id: str,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        status: typing.Optional[GetItemsIdTransactionsRequestStatus] = None,
        start_date: typing.Optional[dt.date] = None,
        end_date: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetItemsIdTransactionsResponse:
        """
        Get all transactions for the specified item

        Parameters
        ----------
        id : str
            Item ID

        page : typing.Optional[int]
            Page number

        limit : typing.Optional[int]
            Number of transactions per page

        status : typing.Optional[GetItemsIdTransactionsRequestStatus]
            Filter by status

        start_date : typing.Optional[dt.date]
            Filter by start date

        end_date : typing.Optional[dt.date]
            Filter by end date

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetItemsIdTransactionsResponse
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.transactions.get_all_transactions_for_an_item(
            id="id",
        )
        """
        _response = self._raw_client.get_all_transactions_for_an_item(
            id,
            page=page,
            limit=limit,
            status=status,
            start_date=start_date,
            end_date=end_date,
            request_options=request_options,
        )
        return _response.data

    def create_a_new_transaction_for_an_item(
        self,
        id_: str,
        *,
        id: str,
        account_id: str,
        transaction_date: dt.date,
        transaction_type: TransactionTransactionType,
        amount: float,
        currency: str,
        created_at: dt.datetime,
        updated_at: dt.datetime,
        security_id: typing.Optional[str] = OMIT,
        settlement_date: typing.Optional[dt.date] = OMIT,
        quantity: typing.Optional[float] = OMIT,
        price: typing.Optional[float] = OMIT,
        fees: typing.Optional[float] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Transaction:
        """
        Create a new transaction for the specified item

        Parameters
        ----------
        id_ : str
            Item ID

        id : str
            Unique identifier for the transaction

        account_id : str
            Account ID this transaction belongs to

        transaction_date : dt.date
            Transaction date

        transaction_type : TransactionTransactionType
            Transaction type

        amount : float
            Transaction amount

        currency : str
            Transaction currency

        created_at : dt.datetime
            Transaction creation timestamp

        updated_at : dt.datetime
            Transaction last updated timestamp

        security_id : typing.Optional[str]
            Security ID this transaction involves

        settlement_date : typing.Optional[dt.date]
            Settlement date

        quantity : typing.Optional[float]
            Transaction quantity

        price : typing.Optional[float]
            Transaction price

        fees : typing.Optional[float]
            Transaction fees

        metadata : typing.Optional[typing.Dict[str, str]]
            Additional transaction metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Transaction
            Transaction created successfully

        Examples
        --------
        import datetime

        from fern import FernApi, TransactionTransactionType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.transactions.create_a_new_transaction_for_an_item(
            id_="id",
            id="id",
            account_id="account_id",
            transaction_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            transaction_type=TransactionTransactionType.BUY,
            amount=1.1,
            currency="currency",
            created_at=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
            updated_at=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.create_a_new_transaction_for_an_item(
            id_,
            id=id,
            account_id=account_id,
            transaction_date=transaction_date,
            transaction_type=transaction_type,
            amount=amount,
            currency=currency,
            created_at=created_at,
            updated_at=updated_at,
            security_id=security_id,
            settlement_date=settlement_date,
            quantity=quantity,
            price=price,
            fees=fees,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    def get_a_transaction_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Transaction:
        """
        Get a transaction by its unique identifier

        Parameters
        ----------
        id : str
            Transaction ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Transaction
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.transactions.get_a_transaction_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_transaction_by_id(id, request_options=request_options)
        return _response.data

    def update_a_transaction(
        self,
        id_: str,
        *,
        id: str,
        account_id: str,
        transaction_date: dt.date,
        transaction_type: TransactionTransactionType,
        amount: float,
        currency: str,
        created_at: dt.datetime,
        updated_at: dt.datetime,
        security_id: typing.Optional[str] = OMIT,
        settlement_date: typing.Optional[dt.date] = OMIT,
        quantity: typing.Optional[float] = OMIT,
        price: typing.Optional[float] = OMIT,
        fees: typing.Optional[float] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Transaction:
        """
        Update a transaction with the provided data

        Parameters
        ----------
        id_ : str
            Transaction ID

        id : str
            Unique identifier for the transaction

        account_id : str
            Account ID this transaction belongs to

        transaction_date : dt.date
            Transaction date

        transaction_type : TransactionTransactionType
            Transaction type

        amount : float
            Transaction amount

        currency : str
            Transaction currency

        created_at : dt.datetime
            Transaction creation timestamp

        updated_at : dt.datetime
            Transaction last updated timestamp

        security_id : typing.Optional[str]
            Security ID this transaction involves

        settlement_date : typing.Optional[dt.date]
            Settlement date

        quantity : typing.Optional[float]
            Transaction quantity

        price : typing.Optional[float]
            Transaction price

        fees : typing.Optional[float]
            Transaction fees

        metadata : typing.Optional[typing.Dict[str, str]]
            Additional transaction metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Transaction
            Transaction updated successfully

        Examples
        --------
        import datetime

        from fern import FernApi, TransactionTransactionType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.transactions.update_a_transaction(
            id_="id",
            id="id",
            account_id="account_id",
            transaction_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            transaction_type=TransactionTransactionType.BUY,
            amount=1.1,
            currency="currency",
            created_at=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
            updated_at=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.update_a_transaction(
            id_,
            id=id,
            account_id=account_id,
            transaction_date=transaction_date,
            transaction_type=transaction_type,
            amount=amount,
            currency=currency,
            created_at=created_at,
            updated_at=updated_at,
            security_id=security_id,
            settlement_date=settlement_date,
            quantity=quantity,
            price=price,
            fees=fees,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    def delete_a_transaction(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a transaction by its unique identifier

        Parameters
        ----------
        id : str
            Transaction ID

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
        client.transactions.delete_a_transaction(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_transaction(id, request_options=request_options)
        return _response.data


class AsyncTransactionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTransactionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTransactionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTransactionsClient
        """
        return self._raw_client

    async def get_all_transactions_for_an_item(
        self,
        id: str,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        status: typing.Optional[GetItemsIdTransactionsRequestStatus] = None,
        start_date: typing.Optional[dt.date] = None,
        end_date: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetItemsIdTransactionsResponse:
        """
        Get all transactions for the specified item

        Parameters
        ----------
        id : str
            Item ID

        page : typing.Optional[int]
            Page number

        limit : typing.Optional[int]
            Number of transactions per page

        status : typing.Optional[GetItemsIdTransactionsRequestStatus]
            Filter by status

        start_date : typing.Optional[dt.date]
            Filter by start date

        end_date : typing.Optional[dt.date]
            Filter by end date

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetItemsIdTransactionsResponse
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.transactions.get_all_transactions_for_an_item(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_transactions_for_an_item(
            id,
            page=page,
            limit=limit,
            status=status,
            start_date=start_date,
            end_date=end_date,
            request_options=request_options,
        )
        return _response.data

    async def create_a_new_transaction_for_an_item(
        self,
        id_: str,
        *,
        id: str,
        account_id: str,
        transaction_date: dt.date,
        transaction_type: TransactionTransactionType,
        amount: float,
        currency: str,
        created_at: dt.datetime,
        updated_at: dt.datetime,
        security_id: typing.Optional[str] = OMIT,
        settlement_date: typing.Optional[dt.date] = OMIT,
        quantity: typing.Optional[float] = OMIT,
        price: typing.Optional[float] = OMIT,
        fees: typing.Optional[float] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Transaction:
        """
        Create a new transaction for the specified item

        Parameters
        ----------
        id_ : str
            Item ID

        id : str
            Unique identifier for the transaction

        account_id : str
            Account ID this transaction belongs to

        transaction_date : dt.date
            Transaction date

        transaction_type : TransactionTransactionType
            Transaction type

        amount : float
            Transaction amount

        currency : str
            Transaction currency

        created_at : dt.datetime
            Transaction creation timestamp

        updated_at : dt.datetime
            Transaction last updated timestamp

        security_id : typing.Optional[str]
            Security ID this transaction involves

        settlement_date : typing.Optional[dt.date]
            Settlement date

        quantity : typing.Optional[float]
            Transaction quantity

        price : typing.Optional[float]
            Transaction price

        fees : typing.Optional[float]
            Transaction fees

        metadata : typing.Optional[typing.Dict[str, str]]
            Additional transaction metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Transaction
            Transaction created successfully

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, TransactionTransactionType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.transactions.create_a_new_transaction_for_an_item(
                id_="id",
                id="id",
                account_id="account_id",
                transaction_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                transaction_type=TransactionTransactionType.BUY,
                amount=1.1,
                currency="currency",
                created_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                updated_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_new_transaction_for_an_item(
            id_,
            id=id,
            account_id=account_id,
            transaction_date=transaction_date,
            transaction_type=transaction_type,
            amount=amount,
            currency=currency,
            created_at=created_at,
            updated_at=updated_at,
            security_id=security_id,
            settlement_date=settlement_date,
            quantity=quantity,
            price=price,
            fees=fees,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    async def get_a_transaction_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Transaction:
        """
        Get a transaction by its unique identifier

        Parameters
        ----------
        id : str
            Transaction ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Transaction
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.transactions.get_a_transaction_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_transaction_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_transaction(
        self,
        id_: str,
        *,
        id: str,
        account_id: str,
        transaction_date: dt.date,
        transaction_type: TransactionTransactionType,
        amount: float,
        currency: str,
        created_at: dt.datetime,
        updated_at: dt.datetime,
        security_id: typing.Optional[str] = OMIT,
        settlement_date: typing.Optional[dt.date] = OMIT,
        quantity: typing.Optional[float] = OMIT,
        price: typing.Optional[float] = OMIT,
        fees: typing.Optional[float] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Transaction:
        """
        Update a transaction with the provided data

        Parameters
        ----------
        id_ : str
            Transaction ID

        id : str
            Unique identifier for the transaction

        account_id : str
            Account ID this transaction belongs to

        transaction_date : dt.date
            Transaction date

        transaction_type : TransactionTransactionType
            Transaction type

        amount : float
            Transaction amount

        currency : str
            Transaction currency

        created_at : dt.datetime
            Transaction creation timestamp

        updated_at : dt.datetime
            Transaction last updated timestamp

        security_id : typing.Optional[str]
            Security ID this transaction involves

        settlement_date : typing.Optional[dt.date]
            Settlement date

        quantity : typing.Optional[float]
            Transaction quantity

        price : typing.Optional[float]
            Transaction price

        fees : typing.Optional[float]
            Transaction fees

        metadata : typing.Optional[typing.Dict[str, str]]
            Additional transaction metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Transaction
            Transaction updated successfully

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, TransactionTransactionType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.transactions.update_a_transaction(
                id_="id",
                id="id",
                account_id="account_id",
                transaction_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                transaction_type=TransactionTransactionType.BUY,
                amount=1.1,
                currency="currency",
                created_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                updated_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_transaction(
            id_,
            id=id,
            account_id=account_id,
            transaction_date=transaction_date,
            transaction_type=transaction_type,
            amount=amount,
            currency=currency,
            created_at=created_at,
            updated_at=updated_at,
            security_id=security_id,
            settlement_date=settlement_date,
            quantity=quantity,
            price=price,
            fees=fees,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_transaction(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a transaction by its unique identifier

        Parameters
        ----------
        id : str
            Transaction ID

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
            await client.transactions.delete_a_transaction(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_transaction(id, request_options=request_options)
        return _response.data
