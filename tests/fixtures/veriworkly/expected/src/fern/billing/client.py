

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.billing_history_response import BillingHistoryResponse
from ..types.billing_portal_response import BillingPortalResponse
from ..types.billing_summary_response import BillingSummaryResponse
from ..types.cancel_checkout_response import CancelCheckoutResponse
from ..types.checkout_response import CheckoutResponse
from ..types.credit_history_response import CreditHistoryResponse
from ..types.credit_pack_checkout_response import CreditPackCheckoutResponse
from ..types.credit_wallet_response import CreditWalletResponse
from .raw_client import AsyncRawBillingClient, RawBillingClient
from .types.checkout_request_interval import CheckoutRequestInterval
from .types.checkout_request_product_key import CheckoutRequestProductKey
from .types.credit_pack_checkout_request_pack_key import CreditPackCheckoutRequestPackKey


OMIT = typing.cast(typing.Any, ...)


class BillingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBillingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBillingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBillingClient
        """
        return self._raw_client

    def get_billing_summary(self, *, request_options: typing.Optional[RequestOptions] = None) -> BillingSummaryResponse:
        """
        Returns the caller's plan, subscription status, entitlements, AI credit wallet, and public
        catalog in one call. Entitlements (e.g. portfolio publishing) and the AI credit wallet are
        two independent systems — a plan can grant one, both, or neither depending on `productKey`.
        Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BillingSummaryResponse
            Billing summary fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.billing.get_billing_summary()
        """
        _response = self._raw_client.get_billing_summary(request_options=request_options)
        return _response.data

    def get_billing_history(self, *, request_options: typing.Optional[RequestOptions] = None) -> BillingHistoryResponse:
        """
        Lists the caller's processed billing webhook events (most recent 50). Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BillingHistoryResponse
            History fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.billing.get_billing_history()
        """
        _response = self._raw_client.get_billing_history(request_options=request_options)
        return _response.data

    def get_credit_wallet(self, *, request_options: typing.Optional[RequestOptions] = None) -> CreditWalletResponse:
        """
        Returns the caller's current AI credit balance, reserved amount, and next expiring grant. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreditWalletResponse
            Wallet fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.billing.get_credit_wallet()
        """
        _response = self._raw_client.get_credit_wallet(request_options=request_options)
        return _response.data

    def get_credit_history(self, *, request_options: typing.Optional[RequestOptions] = None) -> CreditHistoryResponse:
        """
        Lists recent AI credit reservations/commits/releases for the caller's wallet. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreditHistoryResponse
            History fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.billing.get_credit_history()
        """
        _response = self._raw_client.get_credit_history(request_options=request_options)
        return _response.data

    def create_billing_checkout(
        self,
        *,
        interval: CheckoutRequestInterval,
        product_key: typing.Optional[CheckoutRequestProductKey] = OMIT,
        redirect_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CheckoutResponse:
        """
        Creates a hosted Dodo Payments checkout session for a subscription product. `productKey` and
        `interval` are validated against a fixed whitelist (the product catalog) before being handed
        off to Dodo — arbitrary product/interval combinations are rejected with `400`. A Redis lock
        prevents starting a second checkout while one is already in flight. Session-authenticated
        only; blocked for non-admins in production during the current rollout phase.

        Parameters
        ----------
        interval : CheckoutRequestInterval

        product_key : typing.Optional[CheckoutRequestProductKey]
            Validated against a fixed product/interval whitelist before being handed off to the Dodo Payments checkout API.

        redirect_url : typing.Optional[str]
            Relative path (must start with a single `/`) to return to after checkout.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CheckoutResponse
            Checkout session created successfully

        Examples
        --------
        from fern.billing import CheckoutRequestInterval, CheckoutRequestProductKey

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.billing.create_billing_checkout(
            product_key=CheckoutRequestProductKey.PORTFOLIO_PRO,
            interval=CheckoutRequestInterval.MONTHLY,
        )
        """
        _response = self._raw_client.create_billing_checkout(
            interval=interval, product_key=product_key, redirect_url=redirect_url, request_options=request_options
        )
        return _response.data

    def cancel_billing_checkout(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CancelCheckoutResponse:
        """
        Releases the Redis lock created by `POST /billing/checkout`, allowing a new checkout to be started. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelCheckoutResponse
            Checkout cancelled successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.billing.cancel_billing_checkout()
        """
        _response = self._raw_client.cancel_billing_checkout(request_options=request_options)
        return _response.data

    def create_billing_portal(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BillingPortalResponse:
        """
        Creates a Dodo Payments customer portal URL for managing an existing subscription. Session-authenticated only; blocked for non-admins in production during the current rollout phase.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BillingPortalResponse
            Portal session created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.billing.create_billing_portal()
        """
        _response = self._raw_client.create_billing_portal(request_options=request_options)
        return _response.data

    def create_credit_pack_checkout(
        self,
        *,
        pack_key: CreditPackCheckoutRequestPackKey,
        redirect_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreditPackCheckoutResponse:
        """
        Creates a one-time Dodo Payments checkout session for an extra AI credit pack, on top of any
        subscription. Session-authenticated only; blocked for non-admins in production during the
        current rollout phase.

        Parameters
        ----------
        pack_key : CreditPackCheckoutRequestPackKey

        redirect_url : typing.Optional[str]
            Relative path (must start with a single `/`) to return to after checkout.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreditPackCheckoutResponse
            Checkout session created successfully

        Examples
        --------
        from fern.billing import CreditPackCheckoutRequestPackKey

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.billing.create_credit_pack_checkout(
            pack_key=CreditPackCheckoutRequestPackKey.CREDIT_PACK250,
        )
        """
        _response = self._raw_client.create_credit_pack_checkout(
            pack_key=pack_key, redirect_url=redirect_url, request_options=request_options
        )
        return _response.data


class AsyncBillingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBillingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBillingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBillingClient
        """
        return self._raw_client

    async def get_billing_summary(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BillingSummaryResponse:
        """
        Returns the caller's plan, subscription status, entitlements, AI credit wallet, and public
        catalog in one call. Entitlements (e.g. portfolio publishing) and the AI credit wallet are
        two independent systems — a plan can grant one, both, or neither depending on `productKey`.
        Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BillingSummaryResponse
            Billing summary fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.billing.get_billing_summary()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_billing_summary(request_options=request_options)
        return _response.data

    async def get_billing_history(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BillingHistoryResponse:
        """
        Lists the caller's processed billing webhook events (most recent 50). Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BillingHistoryResponse
            History fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.billing.get_billing_history()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_billing_history(request_options=request_options)
        return _response.data

    async def get_credit_wallet(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CreditWalletResponse:
        """
        Returns the caller's current AI credit balance, reserved amount, and next expiring grant. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreditWalletResponse
            Wallet fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.billing.get_credit_wallet()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_credit_wallet(request_options=request_options)
        return _response.data

    async def get_credit_history(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CreditHistoryResponse:
        """
        Lists recent AI credit reservations/commits/releases for the caller's wallet. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreditHistoryResponse
            History fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.billing.get_credit_history()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_credit_history(request_options=request_options)
        return _response.data

    async def create_billing_checkout(
        self,
        *,
        interval: CheckoutRequestInterval,
        product_key: typing.Optional[CheckoutRequestProductKey] = OMIT,
        redirect_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CheckoutResponse:
        """
        Creates a hosted Dodo Payments checkout session for a subscription product. `productKey` and
        `interval` are validated against a fixed whitelist (the product catalog) before being handed
        off to Dodo — arbitrary product/interval combinations are rejected with `400`. A Redis lock
        prevents starting a second checkout while one is already in flight. Session-authenticated
        only; blocked for non-admins in production during the current rollout phase.

        Parameters
        ----------
        interval : CheckoutRequestInterval

        product_key : typing.Optional[CheckoutRequestProductKey]
            Validated against a fixed product/interval whitelist before being handed off to the Dodo Payments checkout API.

        redirect_url : typing.Optional[str]
            Relative path (must start with a single `/`) to return to after checkout.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CheckoutResponse
            Checkout session created successfully

        Examples
        --------
        import asyncio

        from fern.billing import CheckoutRequestInterval, CheckoutRequestProductKey

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.billing.create_billing_checkout(
                product_key=CheckoutRequestProductKey.PORTFOLIO_PRO,
                interval=CheckoutRequestInterval.MONTHLY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_billing_checkout(
            interval=interval, product_key=product_key, redirect_url=redirect_url, request_options=request_options
        )
        return _response.data

    async def cancel_billing_checkout(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CancelCheckoutResponse:
        """
        Releases the Redis lock created by `POST /billing/checkout`, allowing a new checkout to be started. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelCheckoutResponse
            Checkout cancelled successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.billing.cancel_billing_checkout()


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_billing_checkout(request_options=request_options)
        return _response.data

    async def create_billing_portal(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BillingPortalResponse:
        """
        Creates a Dodo Payments customer portal URL for managing an existing subscription. Session-authenticated only; blocked for non-admins in production during the current rollout phase.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BillingPortalResponse
            Portal session created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.billing.create_billing_portal()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_billing_portal(request_options=request_options)
        return _response.data

    async def create_credit_pack_checkout(
        self,
        *,
        pack_key: CreditPackCheckoutRequestPackKey,
        redirect_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreditPackCheckoutResponse:
        """
        Creates a one-time Dodo Payments checkout session for an extra AI credit pack, on top of any
        subscription. Session-authenticated only; blocked for non-admins in production during the
        current rollout phase.

        Parameters
        ----------
        pack_key : CreditPackCheckoutRequestPackKey

        redirect_url : typing.Optional[str]
            Relative path (must start with a single `/`) to return to after checkout.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreditPackCheckoutResponse
            Checkout session created successfully

        Examples
        --------
        import asyncio

        from fern.billing import CreditPackCheckoutRequestPackKey

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.billing.create_credit_pack_checkout(
                pack_key=CreditPackCheckoutRequestPackKey.CREDIT_PACK250,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_credit_pack_checkout(
            pack_key=pack_key, redirect_url=redirect_url, request_options=request_options
        )
        return _response.data
