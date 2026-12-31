

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.unmanaged_wallet import UnmanagedWallet
from ..types.wallet_asset import WalletAsset
from .raw_client import AsyncRawInternalWalletsClient, RawInternalWalletsClient


OMIT = typing.cast(typing.Any, ...)


class InternalWalletsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInternalWalletsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInternalWalletsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInternalWalletsClient
        """
        return self._raw_client

    def list_internal_wallets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UnmanagedWallet]:
        """
        Gets a list of internal wallets.

        **Note**: BTC-based assets belonging to whitelisted addresses cannot be retrieved between 00:00 UTC and 00:01 UTC daily due to third-party provider, Blockchair, being unavailable for this 60 second period. Please wait until the next minute to retrieve BTC-based assets.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UnmanagedWallet]
            A list of internal wallets

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.internal_wallets.list_internal_wallets()
        """
        _response = self._raw_client.list_internal_wallets(request_options=request_options)
        return _response.data

    def create_an_internal_wallet(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UnmanagedWallet:
        """
        Creates a new internal wallet with the requested name.

        Parameters
        ----------
        name : typing.Optional[str]
            the wallet's display name

        customer_ref_id : typing.Optional[str]
            Optional - Sets a customer reference ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnmanagedWallet
            A new wallet object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.internal_wallets.create_an_internal_wallet()
        """
        _response = self._raw_client.create_an_internal_wallet(
            name=name, customer_ref_id=customer_ref_id, request_options=request_options
        )
        return _response.data

    def get_assets_for_internal_wallet(
        self, wallet_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UnmanagedWallet:
        """
        Returns all assets in an internal wallet by ID.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnmanagedWallet
            A Wallet object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.internal_wallets.get_assets_for_internal_wallet(
            wallet_id="walletId",
        )
        """
        _response = self._raw_client.get_assets_for_internal_wallet(wallet_id, request_options=request_options)
        return _response.data

    def delete_an_internal_wallet(
        self, wallet_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an internal wallet by ID.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet to delete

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
        client.internal_wallets.delete_an_internal_wallet(
            wallet_id="walletId",
        )
        """
        _response = self._raw_client.delete_an_internal_wallet(wallet_id, request_options=request_options)
        return _response.data

    def set_an_aml_kyt_customer_reference_id_for_an_internal_wallet(
        self,
        wallet_id: str,
        *,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sets an AML/KYT customer reference ID for the specific internal wallet.

        Parameters
        ----------
        wallet_id : str
            The wallet ID

        customer_ref_id : typing.Optional[str]
            Customer reference ID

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
        client.internal_wallets.set_an_aml_kyt_customer_reference_id_for_an_internal_wallet(
            wallet_id="walletId",
        )
        """
        _response = self._raw_client.set_an_aml_kyt_customer_reference_id_for_an_internal_wallet(
            wallet_id, customer_ref_id=customer_ref_id, request_options=request_options
        )
        return _response.data

    def get_an_asset_from_an_internal_wallet(
        self, wallet_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WalletAsset:
        """
        Returns information for an asset in an internal wallet.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet

        asset_id : str
            The ID of the asset to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WalletAsset
            A Wallet Asset object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.internal_wallets.get_an_asset_from_an_internal_wallet(
            wallet_id="walletId",
            asset_id="assetId",
        )
        """
        _response = self._raw_client.get_an_asset_from_an_internal_wallet(
            wallet_id, asset_id, request_options=request_options
        )
        return _response.data

    def add_an_asset_to_an_internal_wallet(
        self,
        wallet_id: str,
        asset_id: str,
        *,
        address: str,
        tag: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WalletAsset:
        """
        Adds an asset to an existing internal wallet.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet

        asset_id : str
            The ID of the asset to add

        address : str
            The wallet's address or, for EOS wallets, the account name

        tag : typing.Optional[str]
            for XRP wallets, the destination tag; for EOS, the memo; for the fiat providers (BLINC by BCB Group), the Bank Transfer Description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WalletAsset
            A Wallet Asset object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.internal_wallets.add_an_asset_to_an_internal_wallet(
            wallet_id="walletId",
            asset_id="assetId",
            address="address",
        )
        """
        _response = self._raw_client.add_an_asset_to_an_internal_wallet(
            wallet_id, asset_id, address=address, tag=tag, request_options=request_options
        )
        return _response.data

    def delete_a_whitelisted_address_from_an_internal_wallet(
        self, wallet_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a whitelisted address (for an asset) from an internal wallet.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet

        asset_id : str
            The ID of the asset to delete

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
        client.internal_wallets.delete_a_whitelisted_address_from_an_internal_wallet(
            wallet_id="walletId",
            asset_id="assetId",
        )
        """
        _response = self._raw_client.delete_a_whitelisted_address_from_an_internal_wallet(
            wallet_id, asset_id, request_options=request_options
        )
        return _response.data


class AsyncInternalWalletsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInternalWalletsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInternalWalletsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInternalWalletsClient
        """
        return self._raw_client

    async def list_internal_wallets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UnmanagedWallet]:
        """
        Gets a list of internal wallets.

        **Note**: BTC-based assets belonging to whitelisted addresses cannot be retrieved between 00:00 UTC and 00:01 UTC daily due to third-party provider, Blockchair, being unavailable for this 60 second period. Please wait until the next minute to retrieve BTC-based assets.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UnmanagedWallet]
            A list of internal wallets

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.internal_wallets.list_internal_wallets()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_internal_wallets(request_options=request_options)
        return _response.data

    async def create_an_internal_wallet(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UnmanagedWallet:
        """
        Creates a new internal wallet with the requested name.

        Parameters
        ----------
        name : typing.Optional[str]
            the wallet's display name

        customer_ref_id : typing.Optional[str]
            Optional - Sets a customer reference ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnmanagedWallet
            A new wallet object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.internal_wallets.create_an_internal_wallet()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_an_internal_wallet(
            name=name, customer_ref_id=customer_ref_id, request_options=request_options
        )
        return _response.data

    async def get_assets_for_internal_wallet(
        self, wallet_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UnmanagedWallet:
        """
        Returns all assets in an internal wallet by ID.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnmanagedWallet
            A Wallet object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.internal_wallets.get_assets_for_internal_wallet(
                wallet_id="walletId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_assets_for_internal_wallet(wallet_id, request_options=request_options)
        return _response.data

    async def delete_an_internal_wallet(
        self, wallet_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an internal wallet by ID.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet to delete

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
            await client.internal_wallets.delete_an_internal_wallet(
                wallet_id="walletId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_an_internal_wallet(wallet_id, request_options=request_options)
        return _response.data

    async def set_an_aml_kyt_customer_reference_id_for_an_internal_wallet(
        self,
        wallet_id: str,
        *,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sets an AML/KYT customer reference ID for the specific internal wallet.

        Parameters
        ----------
        wallet_id : str
            The wallet ID

        customer_ref_id : typing.Optional[str]
            Customer reference ID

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
            await client.internal_wallets.set_an_aml_kyt_customer_reference_id_for_an_internal_wallet(
                wallet_id="walletId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_an_aml_kyt_customer_reference_id_for_an_internal_wallet(
            wallet_id, customer_ref_id=customer_ref_id, request_options=request_options
        )
        return _response.data

    async def get_an_asset_from_an_internal_wallet(
        self, wallet_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WalletAsset:
        """
        Returns information for an asset in an internal wallet.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet

        asset_id : str
            The ID of the asset to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WalletAsset
            A Wallet Asset object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.internal_wallets.get_an_asset_from_an_internal_wallet(
                wallet_id="walletId",
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_an_asset_from_an_internal_wallet(
            wallet_id, asset_id, request_options=request_options
        )
        return _response.data

    async def add_an_asset_to_an_internal_wallet(
        self,
        wallet_id: str,
        asset_id: str,
        *,
        address: str,
        tag: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WalletAsset:
        """
        Adds an asset to an existing internal wallet.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet

        asset_id : str
            The ID of the asset to add

        address : str
            The wallet's address or, for EOS wallets, the account name

        tag : typing.Optional[str]
            for XRP wallets, the destination tag; for EOS, the memo; for the fiat providers (BLINC by BCB Group), the Bank Transfer Description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WalletAsset
            A Wallet Asset object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.internal_wallets.add_an_asset_to_an_internal_wallet(
                wallet_id="walletId",
                asset_id="assetId",
                address="address",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_an_asset_to_an_internal_wallet(
            wallet_id, asset_id, address=address, tag=tag, request_options=request_options
        )
        return _response.data

    async def delete_a_whitelisted_address_from_an_internal_wallet(
        self, wallet_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a whitelisted address (for an asset) from an internal wallet.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet

        asset_id : str
            The ID of the asset to delete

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
            await client.internal_wallets.delete_a_whitelisted_address_from_an_internal_wallet(
                wallet_id="walletId",
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_whitelisted_address_from_an_internal_wallet(
            wallet_id, asset_id, request_options=request_options
        )
        return _response.data
