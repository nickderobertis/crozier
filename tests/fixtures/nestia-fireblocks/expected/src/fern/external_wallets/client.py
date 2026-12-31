

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.external_wallet_asset import ExternalWalletAsset
from ..types.unmanaged_wallet import UnmanagedWallet
from .raw_client import AsyncRawExternalWalletsClient, RawExternalWalletsClient
from .types.post_external_wallets_wallet_id_asset_id_request_body import PostExternalWalletsWalletIdAssetIdRequestBody


OMIT = typing.cast(typing.Any, ...)


class ExternalWalletsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExternalWalletsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExternalWalletsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExternalWalletsClient
        """
        return self._raw_client

    def list_external_wallets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UnmanagedWallet]:
        """
        Gets a list of external wallets under the workspace.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UnmanagedWallet]
            A list of external wallets

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.external_wallets.list_external_wallets()
        """
        _response = self._raw_client.list_external_wallets(request_options=request_options)
        return _response.data

    def create_an_external_wallet(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UnmanagedWallet:
        """
        Creates a new external wallet with the requested name.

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
            A Wallet object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.external_wallets.create_an_external_wallet()
        """
        _response = self._raw_client.create_an_external_wallet(
            name=name, customer_ref_id=customer_ref_id, request_options=request_options
        )
        return _response.data

    def find_an_external_wallet(
        self, wallet_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UnmanagedWallet:
        """
        Returns an external wallet by ID.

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
        client.external_wallets.find_an_external_wallet(
            wallet_id="walletId",
        )
        """
        _response = self._raw_client.find_an_external_wallet(wallet_id, request_options=request_options)
        return _response.data

    def delete_an_external_wallet(
        self, wallet_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an external wallet by ID.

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
        client.external_wallets.delete_an_external_wallet(
            wallet_id="walletId",
        )
        """
        _response = self._raw_client.delete_an_external_wallet(wallet_id, request_options=request_options)
        return _response.data

    def set_an_aml_customer_reference_id_for_an_external_wallet(
        self,
        wallet_id: str,
        *,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sets an AML/KYT customer reference ID for the specific external wallet.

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
        client.external_wallets.set_an_aml_customer_reference_id_for_an_external_wallet(
            wallet_id="walletId",
        )
        """
        _response = self._raw_client.set_an_aml_customer_reference_id_for_an_external_wallet(
            wallet_id, customer_ref_id=customer_ref_id, request_options=request_options
        )
        return _response.data

    def get_an_asset_from_an_external_wallet(
        self, wallet_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExternalWalletAsset:
        """
        Returns an external wallet by wallet ID and asset ID.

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
        ExternalWalletAsset
            A Wallet Asset object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.external_wallets.get_an_asset_from_an_external_wallet(
            wallet_id="walletId",
            asset_id="assetId",
        )
        """
        _response = self._raw_client.get_an_asset_from_an_external_wallet(
            wallet_id, asset_id, request_options=request_options
        )
        return _response.data

    def add_an_asset_to_an_external_wallet(
        self,
        wallet_id: str,
        asset_id: str,
        *,
        request: PostExternalWalletsWalletIdAssetIdRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExternalWalletAsset:
        """
        Adds an asset to an existing external wallet.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet

        asset_id : str
            The ID of the asset to add

        request : PostExternalWalletsWalletIdAssetIdRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExternalWalletAsset
            A Wallet Asset object

        Examples
        --------
        from fern.external_wallets import (
            PostExternalWalletsWalletIdAssetIdRequestBodyAddress,
        )

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.external_wallets.add_an_asset_to_an_external_wallet(
            wallet_id="walletId",
            asset_id="assetId",
            request=PostExternalWalletsWalletIdAssetIdRequestBodyAddress(
                address="address",
            ),
        )
        """
        _response = self._raw_client.add_an_asset_to_an_external_wallet(
            wallet_id, asset_id, request=request, request_options=request_options
        )
        return _response.data

    def delete_an_asset_from_an_external_wallet(
        self, wallet_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an external wallet asset by ID.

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
        client.external_wallets.delete_an_asset_from_an_external_wallet(
            wallet_id="walletId",
            asset_id="assetId",
        )
        """
        _response = self._raw_client.delete_an_asset_from_an_external_wallet(
            wallet_id, asset_id, request_options=request_options
        )
        return _response.data


class AsyncExternalWalletsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExternalWalletsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExternalWalletsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExternalWalletsClient
        """
        return self._raw_client

    async def list_external_wallets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UnmanagedWallet]:
        """
        Gets a list of external wallets under the workspace.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UnmanagedWallet]
            A list of external wallets

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.external_wallets.list_external_wallets()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_external_wallets(request_options=request_options)
        return _response.data

    async def create_an_external_wallet(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UnmanagedWallet:
        """
        Creates a new external wallet with the requested name.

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
            await client.external_wallets.create_an_external_wallet()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_an_external_wallet(
            name=name, customer_ref_id=customer_ref_id, request_options=request_options
        )
        return _response.data

    async def find_an_external_wallet(
        self, wallet_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UnmanagedWallet:
        """
        Returns an external wallet by ID.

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
            await client.external_wallets.find_an_external_wallet(
                wallet_id="walletId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_an_external_wallet(wallet_id, request_options=request_options)
        return _response.data

    async def delete_an_external_wallet(
        self, wallet_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an external wallet by ID.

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
            await client.external_wallets.delete_an_external_wallet(
                wallet_id="walletId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_an_external_wallet(wallet_id, request_options=request_options)
        return _response.data

    async def set_an_aml_customer_reference_id_for_an_external_wallet(
        self,
        wallet_id: str,
        *,
        customer_ref_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sets an AML/KYT customer reference ID for the specific external wallet.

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
            await client.external_wallets.set_an_aml_customer_reference_id_for_an_external_wallet(
                wallet_id="walletId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_an_aml_customer_reference_id_for_an_external_wallet(
            wallet_id, customer_ref_id=customer_ref_id, request_options=request_options
        )
        return _response.data

    async def get_an_asset_from_an_external_wallet(
        self, wallet_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExternalWalletAsset:
        """
        Returns an external wallet by wallet ID and asset ID.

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
        ExternalWalletAsset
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
            await client.external_wallets.get_an_asset_from_an_external_wallet(
                wallet_id="walletId",
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_an_asset_from_an_external_wallet(
            wallet_id, asset_id, request_options=request_options
        )
        return _response.data

    async def add_an_asset_to_an_external_wallet(
        self,
        wallet_id: str,
        asset_id: str,
        *,
        request: PostExternalWalletsWalletIdAssetIdRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExternalWalletAsset:
        """
        Adds an asset to an existing external wallet.

        Parameters
        ----------
        wallet_id : str
            The ID of the wallet

        asset_id : str
            The ID of the asset to add

        request : PostExternalWalletsWalletIdAssetIdRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExternalWalletAsset
            A Wallet Asset object

        Examples
        --------
        import asyncio

        from fern.external_wallets import (
            PostExternalWalletsWalletIdAssetIdRequestBodyAddress,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.external_wallets.add_an_asset_to_an_external_wallet(
                wallet_id="walletId",
                asset_id="assetId",
                request=PostExternalWalletsWalletIdAssetIdRequestBodyAddress(
                    address="address",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_an_asset_to_an_external_wallet(
            wallet_id, asset_id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_an_asset_from_an_external_wallet(
        self, wallet_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an external wallet asset by ID.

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
            await client.external_wallets.delete_an_asset_from_an_external_wallet(
                wallet_id="walletId",
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_an_asset_from_an_external_wallet(
            wallet_id, asset_id, request_options=request_options
        )
        return _response.data
