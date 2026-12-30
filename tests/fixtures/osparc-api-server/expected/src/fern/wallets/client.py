

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.licensed_item_checkout_get import LicensedItemCheckoutGet
from ..types.page_licensed_item_get import PageLicensedItemGet
from ..types.wallet_get_with_available_credits_legacy import WalletGetWithAvailableCreditsLegacy
from ..types.wallet_id_int import WalletIdInt
from .raw_client import AsyncRawWalletsClient, RawWalletsClient


OMIT = typing.cast(typing.Any, ...)


class WalletsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWalletsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWalletsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWalletsClient
        """
        return self._raw_client

    def get_default_wallet(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WalletGetWithAvailableCreditsLegacy:
        """
        Get default wallet

        New in *version 0.7*

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WalletGetWithAvailableCreditsLegacy
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.wallets.get_default_wallet()
        """
        _response = self._raw_client.get_default_wallet(request_options=request_options)
        return _response.data

    def get_wallet(
        self, wallet_id: WalletIdInt, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WalletGetWithAvailableCreditsLegacy:
        """
        Get wallet

        New in *version 0.7*

        Parameters
        ----------
        wallet_id : WalletIdInt

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WalletGetWithAvailableCreditsLegacy
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.wallets.get_wallet(
            wallet_id=1,
        )
        """
        _response = self._raw_client.get_wallet(wallet_id, request_options=request_options)
        return _response.data

    def get_available_licensed_items_for_wallet(
        self,
        wallet_id: WalletIdInt,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageLicensedItemGet:
        """
        Get all available licensed items for a given wallet

        New in *version 0.6*

        Parameters
        ----------
        wallet_id : WalletIdInt

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageLicensedItemGet
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.wallets.get_available_licensed_items_for_wallet(
            wallet_id=1,
        )
        """
        _response = self._raw_client.get_available_licensed_items_for_wallet(
            wallet_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def checkout_licensed_item(
        self,
        wallet_id: WalletIdInt,
        licensed_item_id: str,
        *,
        number_of_seats: int,
        service_run_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LicensedItemCheckoutGet:
        """
        Checkout licensed item

        Parameters
        ----------
        wallet_id : WalletIdInt

        licensed_item_id : str

        number_of_seats : int

        service_run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LicensedItemCheckoutGet
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.wallets.checkout_licensed_item(
            wallet_id=1,
            licensed_item_id="licensed_item_id",
            number_of_seats=1,
            service_run_id="service_run_id",
        )
        """
        _response = self._raw_client.checkout_licensed_item(
            wallet_id,
            licensed_item_id,
            number_of_seats=number_of_seats,
            service_run_id=service_run_id,
            request_options=request_options,
        )
        return _response.data


class AsyncWalletsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWalletsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWalletsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWalletsClient
        """
        return self._raw_client

    async def get_default_wallet(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WalletGetWithAvailableCreditsLegacy:
        """
        Get default wallet

        New in *version 0.7*

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WalletGetWithAvailableCreditsLegacy
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.wallets.get_default_wallet()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_default_wallet(request_options=request_options)
        return _response.data

    async def get_wallet(
        self, wallet_id: WalletIdInt, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WalletGetWithAvailableCreditsLegacy:
        """
        Get wallet

        New in *version 0.7*

        Parameters
        ----------
        wallet_id : WalletIdInt

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WalletGetWithAvailableCreditsLegacy
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.wallets.get_wallet(
                wallet_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_wallet(wallet_id, request_options=request_options)
        return _response.data

    async def get_available_licensed_items_for_wallet(
        self,
        wallet_id: WalletIdInt,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageLicensedItemGet:
        """
        Get all available licensed items for a given wallet

        New in *version 0.6*

        Parameters
        ----------
        wallet_id : WalletIdInt

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageLicensedItemGet
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.wallets.get_available_licensed_items_for_wallet(
                wallet_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_available_licensed_items_for_wallet(
            wallet_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def checkout_licensed_item(
        self,
        wallet_id: WalletIdInt,
        licensed_item_id: str,
        *,
        number_of_seats: int,
        service_run_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LicensedItemCheckoutGet:
        """
        Checkout licensed item

        Parameters
        ----------
        wallet_id : WalletIdInt

        licensed_item_id : str

        number_of_seats : int

        service_run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LicensedItemCheckoutGet
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.wallets.checkout_licensed_item(
                wallet_id=1,
                licensed_item_id="licensed_item_id",
                number_of_seats=1,
                service_run_id="service_run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.checkout_licensed_item(
            wallet_id,
            licensed_item_id,
            number_of_seats=number_of_seats,
            service_run_id=service_run_id,
            request_options=request_options,
        )
        return _response.data
