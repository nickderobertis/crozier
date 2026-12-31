

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.exchange_account import ExchangeAccount
from ..types.exchange_asset import ExchangeAsset
from ..types.trading_account_type import TradingAccountType
from .raw_client import AsyncRawExchangeAccountsClient, RawExchangeAccountsClient


OMIT = typing.cast(typing.Any, ...)


class ExchangeAccountsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExchangeAccountsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExchangeAccountsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExchangeAccountsClient
        """
        return self._raw_client

    def list_exchange_accounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ExchangeAccount]:
        """
        Returns all exchange accounts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ExchangeAccount]
            An ExchangeAccount object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.exchange_accounts.list_exchange_accounts()
        """
        _response = self._raw_client.list_exchange_accounts(request_options=request_options)
        return _response.data

    def find_a_specific_exchange_account(
        self, exchange_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExchangeAccount:
        """
        Returns an exchange account by ID.

        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account to return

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
        client.exchange_accounts.find_a_specific_exchange_account(
            exchange_account_id="exchangeAccountId",
        )
        """
        _response = self._raw_client.find_a_specific_exchange_account(
            exchange_account_id, request_options=request_options
        )
        return _response.data

    def internal_tranfer_for_exchange_accounts(
        self,
        exchange_account_id: str,
        *,
        asset: typing.Optional[str] = OMIT,
        amount: typing.Optional[str] = OMIT,
        source_type: typing.Optional[TradingAccountType] = OMIT,
        dest_type: typing.Optional[TradingAccountType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Transfers funds between trading accounts under the same exchange account.

        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account to return

        asset : typing.Optional[str]

        amount : typing.Optional[str]

        source_type : typing.Optional[TradingAccountType]

        dest_type : typing.Optional[TradingAccountType]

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
            token="YOUR_TOKEN",
        )
        client.exchange_accounts.internal_tranfer_for_exchange_accounts(
            exchange_account_id="exchangeAccountId",
        )
        """
        _response = self._raw_client.internal_tranfer_for_exchange_accounts(
            exchange_account_id,
            asset=asset,
            amount=amount,
            source_type=source_type,
            dest_type=dest_type,
            request_options=request_options,
        )
        return _response.data

    def convert_exchange_account_funds_from_the_source_asset_to_the_destination_asset_coinbase_usd_to_usdc_usdc_to_usd_and_bitso_mxn_to_usd_are_supported_conversions(
        self,
        exchange_account_id: str,
        *,
        src_asset: str,
        dest_asset: str,
        amount: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account. Please make sure the exchange supports conversions. To find the ID of your exchange account, use GET/exchange_accounts.

        src_asset : str
            Name of the source asset (must be in a currency that is supported for conversions in the selected exchange type that corresponds to your exchange ID)

        dest_asset : str
            Name of the destination asset (must be in a currency that is supported for conversions in the selected exchange type that corresponds to your exchange ID)

        amount : float
            The amount to transfer (in the currency of the source asset)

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
            token="YOUR_TOKEN",
        )
        client.exchange_accounts.convert_exchange_account_funds_from_the_source_asset_to_the_destination_asset_coinbase_usd_to_usdc_usdc_to_usd_and_bitso_mxn_to_usd_are_supported_conversions(
            exchange_account_id="exchangeAccountId",
            src_asset="srcAsset",
            dest_asset="destAsset",
            amount=1.1,
        )
        """
        _response = self._raw_client.convert_exchange_account_funds_from_the_source_asset_to_the_destination_asset_coinbase_usd_to_usdc_usdc_to_usd_and_bitso_mxn_to_usd_are_supported_conversions(
            exchange_account_id,
            src_asset=src_asset,
            dest_asset=dest_asset,
            amount=amount,
            request_options=request_options,
        )
        return _response.data

    def find_an_asset_for_an_exchange_account(
        self, exchange_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExchangeAsset:
        """
        Returns an asset for an exchange account.

        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account to return

        asset_id : str
            The ID of the asset to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExchangeAsset
            An ExchangeAccountAsset object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.exchange_accounts.find_an_asset_for_an_exchange_account(
            exchange_account_id="exchangeAccountId",
            asset_id="assetId",
        )
        """
        _response = self._raw_client.find_an_asset_for_an_exchange_account(
            exchange_account_id, asset_id, request_options=request_options
        )
        return _response.data


class AsyncExchangeAccountsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExchangeAccountsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExchangeAccountsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExchangeAccountsClient
        """
        return self._raw_client

    async def list_exchange_accounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ExchangeAccount]:
        """
        Returns all exchange accounts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ExchangeAccount]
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
            await client.exchange_accounts.list_exchange_accounts()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_exchange_accounts(request_options=request_options)
        return _response.data

    async def find_a_specific_exchange_account(
        self, exchange_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExchangeAccount:
        """
        Returns an exchange account by ID.

        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account to return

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
            await client.exchange_accounts.find_a_specific_exchange_account(
                exchange_account_id="exchangeAccountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_a_specific_exchange_account(
            exchange_account_id, request_options=request_options
        )
        return _response.data

    async def internal_tranfer_for_exchange_accounts(
        self,
        exchange_account_id: str,
        *,
        asset: typing.Optional[str] = OMIT,
        amount: typing.Optional[str] = OMIT,
        source_type: typing.Optional[TradingAccountType] = OMIT,
        dest_type: typing.Optional[TradingAccountType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Transfers funds between trading accounts under the same exchange account.

        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account to return

        asset : typing.Optional[str]

        amount : typing.Optional[str]

        source_type : typing.Optional[TradingAccountType]

        dest_type : typing.Optional[TradingAccountType]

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.exchange_accounts.internal_tranfer_for_exchange_accounts(
                exchange_account_id="exchangeAccountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.internal_tranfer_for_exchange_accounts(
            exchange_account_id,
            asset=asset,
            amount=amount,
            source_type=source_type,
            dest_type=dest_type,
            request_options=request_options,
        )
        return _response.data

    async def convert_exchange_account_funds_from_the_source_asset_to_the_destination_asset_coinbase_usd_to_usdc_usdc_to_usd_and_bitso_mxn_to_usd_are_supported_conversions(
        self,
        exchange_account_id: str,
        *,
        src_asset: str,
        dest_asset: str,
        amount: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account. Please make sure the exchange supports conversions. To find the ID of your exchange account, use GET/exchange_accounts.

        src_asset : str
            Name of the source asset (must be in a currency that is supported for conversions in the selected exchange type that corresponds to your exchange ID)

        dest_asset : str
            Name of the destination asset (must be in a currency that is supported for conversions in the selected exchange type that corresponds to your exchange ID)

        amount : float
            The amount to transfer (in the currency of the source asset)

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.exchange_accounts.convert_exchange_account_funds_from_the_source_asset_to_the_destination_asset_coinbase_usd_to_usdc_usdc_to_usd_and_bitso_mxn_to_usd_are_supported_conversions(
                exchange_account_id="exchangeAccountId",
                src_asset="srcAsset",
                dest_asset="destAsset",
                amount=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.convert_exchange_account_funds_from_the_source_asset_to_the_destination_asset_coinbase_usd_to_usdc_usdc_to_usd_and_bitso_mxn_to_usd_are_supported_conversions(
            exchange_account_id,
            src_asset=src_asset,
            dest_asset=dest_asset,
            amount=amount,
            request_options=request_options,
        )
        return _response.data

    async def find_an_asset_for_an_exchange_account(
        self, exchange_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExchangeAsset:
        """
        Returns an asset for an exchange account.

        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account to return

        asset_id : str
            The ID of the asset to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExchangeAsset
            An ExchangeAccountAsset object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.exchange_accounts.find_an_asset_for_an_exchange_account(
                exchange_account_id="exchangeAccountId",
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_an_asset_for_an_exchange_account(
            exchange_account_id, asset_id, request_options=request_options
        )
        return _response.data
