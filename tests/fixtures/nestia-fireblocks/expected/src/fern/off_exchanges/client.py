

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_transaction_response import CreateTransactionResponse
from ..types.exchange_account import ExchangeAccount
from ..types.get_settlement_response import GetSettlementResponse
from ..types.settlement_response import SettlementResponse
from ..types.transaction_request import TransactionRequest
from .raw_client import AsyncRawOffExchangesClient, RawOffExchangesClient


OMIT = typing.cast(typing.Any, ...)


class OffExchangesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOffExchangesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOffExchangesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOffExchangesClient
        """
        return self._raw_client

    def add_collateral(
        self,
        *,
        transaction_request: typing.Optional[TransactionRequest] = OMIT,
        is_src_collateral: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateTransactionResponse:
        """
        add collateral, create deposit request

        Parameters
        ----------
        transaction_request : typing.Optional[TransactionRequest]

        is_src_collateral : typing.Optional[bool]
            optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateTransactionResponse
            A transaction object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.off_exchanges.add_collateral()
        """
        _response = self._raw_client.add_collateral(
            transaction_request=transaction_request,
            is_src_collateral=is_src_collateral,
            request_options=request_options,
        )
        return _response.data

    def remove_collateral(
        self,
        *,
        transaction_request: typing.Optional[TransactionRequest] = OMIT,
        is_dst_collateral: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateTransactionResponse:
        """
        remove collateral, create withdraw request

        Parameters
        ----------
        transaction_request : typing.Optional[TransactionRequest]

        is_dst_collateral : typing.Optional[bool]
            optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateTransactionResponse
            A transaction object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.off_exchanges.remove_collateral()
        """
        _response = self._raw_client.remove_collateral(
            transaction_request=transaction_request,
            is_dst_collateral=is_dst_collateral,
            request_options=request_options,
        )
        return _response.data

    def create_settlement_for_a_trader(
        self,
        *,
        main_exchange_account_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementResponse:
        """
        create settlement for a trader

        Parameters
        ----------
        main_exchange_account_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementResponse
            A settlement object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.off_exchanges.create_settlement_for_a_trader()
        """
        _response = self._raw_client.create_settlement_for_a_trader(
            main_exchange_account_id=main_exchange_account_id, request_options=request_options
        )
        return _response.data

    def get_settlements_transactions_from_exchange(
        self, *, main_exchange_account_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetSettlementResponse:
        """
        get settlements transactions from exchange

        Parameters
        ----------
        main_exchange_account_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSettlementResponse
            A settlement transactions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.off_exchanges.get_settlements_transactions_from_exchange(
            main_exchange_account_id="mainExchangeAccountId",
        )
        """
        _response = self._raw_client.get_settlements_transactions_from_exchange(
            main_exchange_account_id=main_exchange_account_id, request_options=request_options
        )
        return _response.data

    def find_a_specific_collateral_exchange_account(
        self, main_exchange_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExchangeAccount:
        """
        Returns a collateral account by mainExchangeAccountId.

        Parameters
        ----------
        main_exchange_account_id : str
            The id of the main exchange account for which the requested collateral account is associated with

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExchangeAccount
            An ExchangeAccount object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.off_exchanges.find_a_specific_collateral_exchange_account(
            main_exchange_account_id="mainExchangeAccountId",
        )
        """
        _response = self._raw_client.find_a_specific_collateral_exchange_account(
            main_exchange_account_id, request_options=request_options
        )
        return _response.data


class AsyncOffExchangesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOffExchangesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOffExchangesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOffExchangesClient
        """
        return self._raw_client

    async def add_collateral(
        self,
        *,
        transaction_request: typing.Optional[TransactionRequest] = OMIT,
        is_src_collateral: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateTransactionResponse:
        """
        add collateral, create deposit request

        Parameters
        ----------
        transaction_request : typing.Optional[TransactionRequest]

        is_src_collateral : typing.Optional[bool]
            optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateTransactionResponse
            A transaction object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.off_exchanges.add_collateral()


        asyncio.run(main())
        """
        _response = await self._raw_client.add_collateral(
            transaction_request=transaction_request,
            is_src_collateral=is_src_collateral,
            request_options=request_options,
        )
        return _response.data

    async def remove_collateral(
        self,
        *,
        transaction_request: typing.Optional[TransactionRequest] = OMIT,
        is_dst_collateral: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateTransactionResponse:
        """
        remove collateral, create withdraw request

        Parameters
        ----------
        transaction_request : typing.Optional[TransactionRequest]

        is_dst_collateral : typing.Optional[bool]
            optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateTransactionResponse
            A transaction object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.off_exchanges.remove_collateral()


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_collateral(
            transaction_request=transaction_request,
            is_dst_collateral=is_dst_collateral,
            request_options=request_options,
        )
        return _response.data

    async def create_settlement_for_a_trader(
        self,
        *,
        main_exchange_account_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementResponse:
        """
        create settlement for a trader

        Parameters
        ----------
        main_exchange_account_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementResponse
            A settlement object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.off_exchanges.create_settlement_for_a_trader()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_settlement_for_a_trader(
            main_exchange_account_id=main_exchange_account_id, request_options=request_options
        )
        return _response.data

    async def get_settlements_transactions_from_exchange(
        self, *, main_exchange_account_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetSettlementResponse:
        """
        get settlements transactions from exchange

        Parameters
        ----------
        main_exchange_account_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSettlementResponse
            A settlement transactions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.off_exchanges.get_settlements_transactions_from_exchange(
                main_exchange_account_id="mainExchangeAccountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_settlements_transactions_from_exchange(
            main_exchange_account_id=main_exchange_account_id, request_options=request_options
        )
        return _response.data

    async def find_a_specific_collateral_exchange_account(
        self, main_exchange_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExchangeAccount:
        """
        Returns a collateral account by mainExchangeAccountId.

        Parameters
        ----------
        main_exchange_account_id : str
            The id of the main exchange account for which the requested collateral account is associated with

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExchangeAccount
            An ExchangeAccount object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.off_exchanges.find_a_specific_collateral_exchange_account(
                main_exchange_account_id="mainExchangeAccountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_a_specific_collateral_exchange_account(
            main_exchange_account_id, request_options=request_options
        )
        return _response.data
