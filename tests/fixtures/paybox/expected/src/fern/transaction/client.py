

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.transaction_send_query import TransactionSendQuery
from ..types.txn_get_query_by_hash import TxnGetQueryByHash
from ..types.txn_get_response_by_hash import TxnGetResponseByHash
from .raw_client import AsyncRawTransactionClient, RawTransactionClient
from .types.get_all_response import GetAllResponse
from .types.get_many_request_txn_query import GetManyRequestTxnQuery
from .types.get_many_response import GetManyResponse
from .types.send_response import SendResponse


OMIT = typing.cast(typing.Any, ...)


class TransactionClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTransactionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTransactionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTransactionClient
        """
        return self._raw_client

    def send(
        self,
        *,
        transaction_send: TransactionSendQuery,
        authorization: str,
        to: str,
        amount: float,
        currency: str,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SendResponse:
        """
        Transaction send endpoint

        Parameters
        ----------
        transaction_send : TransactionSendQuery
            The Transaction query object

        authorization : str
            Access token for authentication

        to : str

        amount : float

        currency : str

        note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SendResponse
            OK

        Examples
        --------
        from fern import FernApi, TransactionSendQuery

        client = FernApi()
        client.transaction.send(
            authorization="authorization",
            transaction_send=TransactionSendQuery(),
            to="to",
            amount=1.1,
            currency="currency",
        )
        """
        _response = self._raw_client.send(
            transaction_send=transaction_send,
            authorization=authorization,
            to=to,
            amount=amount,
            currency=currency,
            note=note,
            request_options=request_options,
        )
        return _response.data

    def get_txn(
        self,
        *,
        txn_hash: TxnGetQueryByHash,
        authorization: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TxnGetResponseByHash:
        """
        Transaction get by hash endpoint

        Parameters
        ----------
        txn_hash : TxnGetQueryByHash
            The Get Transaction query object

        authorization : str
            Access token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TxnGetResponseByHash
            Transaction from database

        Examples
        --------
        from fern import FernApi, TxnGetQueryByHash

        client = FernApi()
        client.transaction.get_txn(
            authorization="authorization",
            txn_hash=TxnGetQueryByHash(),
        )
        """
        _response = self._raw_client.get_txn(
            txn_hash=txn_hash, authorization=authorization, request_options=request_options
        )
        return _response.data

    def get_many(
        self,
        *,
        txn_query: GetManyRequestTxnQuery,
        authorization: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetManyResponse:
        """
        Get Transactions based on networks and count endpoint

        Parameters
        ----------
        txn_query : GetManyRequestTxnQuery
            Network/s and counts Transaction query object

        authorization : str
            Access token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetManyResponse
            Some client transaction response

        Examples
        --------
        from fern.transaction import GetManyRequestTxnQuery

        from fern import FernApi

        client = FernApi()
        client.transaction.get_many(
            authorization="authorization",
            txn_query=GetManyRequestTxnQuery(),
        )
        """
        _response = self._raw_client.get_many(
            txn_query=txn_query, authorization=authorization, request_options=request_options
        )
        return _response.data

    def get_all(self, *, authorization: str, request_options: typing.Optional[RequestOptions] = None) -> GetAllResponse:
        """
        Get all Transaction for client endpoint

        Parameters
        ----------
        authorization : str
            Access token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllResponse
            Get all the client transaction response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.transaction.get_all(
            authorization="Authorization",
        )
        """
        _response = self._raw_client.get_all(authorization=authorization, request_options=request_options)
        return _response.data


class AsyncTransactionClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTransactionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTransactionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTransactionClient
        """
        return self._raw_client

    async def send(
        self,
        *,
        transaction_send: TransactionSendQuery,
        authorization: str,
        to: str,
        amount: float,
        currency: str,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SendResponse:
        """
        Transaction send endpoint

        Parameters
        ----------
        transaction_send : TransactionSendQuery
            The Transaction query object

        authorization : str
            Access token for authentication

        to : str

        amount : float

        currency : str

        note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SendResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, TransactionSendQuery

        client = AsyncFernApi()


        async def main() -> None:
            await client.transaction.send(
                authorization="authorization",
                transaction_send=TransactionSendQuery(),
                to="to",
                amount=1.1,
                currency="currency",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send(
            transaction_send=transaction_send,
            authorization=authorization,
            to=to,
            amount=amount,
            currency=currency,
            note=note,
            request_options=request_options,
        )
        return _response.data

    async def get_txn(
        self,
        *,
        txn_hash: TxnGetQueryByHash,
        authorization: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TxnGetResponseByHash:
        """
        Transaction get by hash endpoint

        Parameters
        ----------
        txn_hash : TxnGetQueryByHash
            The Get Transaction query object

        authorization : str
            Access token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TxnGetResponseByHash
            Transaction from database

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, TxnGetQueryByHash

        client = AsyncFernApi()


        async def main() -> None:
            await client.transaction.get_txn(
                authorization="authorization",
                txn_hash=TxnGetQueryByHash(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_txn(
            txn_hash=txn_hash, authorization=authorization, request_options=request_options
        )
        return _response.data

    async def get_many(
        self,
        *,
        txn_query: GetManyRequestTxnQuery,
        authorization: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetManyResponse:
        """
        Get Transactions based on networks and count endpoint

        Parameters
        ----------
        txn_query : GetManyRequestTxnQuery
            Network/s and counts Transaction query object

        authorization : str
            Access token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetManyResponse
            Some client transaction response

        Examples
        --------
        import asyncio

        from fern.transaction import GetManyRequestTxnQuery

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.transaction.get_many(
                authorization="authorization",
                txn_query=GetManyRequestTxnQuery(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_many(
            txn_query=txn_query, authorization=authorization, request_options=request_options
        )
        return _response.data

    async def get_all(
        self, *, authorization: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllResponse:
        """
        Get all Transaction for client endpoint

        Parameters
        ----------
        authorization : str
            Access token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllResponse
            Get all the client transaction response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.transaction.get_all(
                authorization="Authorization",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all(authorization=authorization, request_options=request_options)
        return _response.data
