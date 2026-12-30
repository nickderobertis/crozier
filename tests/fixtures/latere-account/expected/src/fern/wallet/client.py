

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.checkout import Checkout
from ..types.forecast import Forecast
from ..types.spend import Spend
from ..types.wallet import Wallet
from .raw_client import AsyncRawWalletClient, RawWalletClient


OMIT = typing.cast(typing.Any, ...)


class WalletClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWalletClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWalletClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWalletClient
        """
        return self._raw_client

    def read_wallet(self, *, request_options: typing.Optional[RequestOptions] = None) -> Wallet:
        """
        The wallet of the caller's context, which every turn priced above zero is charged to: its state, the credit left, whether it has ever held bought credit, the person's next recurring grant, and what adding credit takes where the caller may add it, or, for an organization that pays after it spends, when its monthly limit opens again. A member of an organization reads the state alone, and that date. The read posts no recurring grant.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Wallet
            The wallet.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.wallet.read_wallet()
        """
        _response = self._raw_client.read_wallet(request_options=request_options)
        return _response.data

    def start_checkout(
        self,
        *,
        amount_micro: int,
        cancel_url: str,
        success_url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Checkout:
        """
        Opens a payment page for credit in the wallet of the caller's context and answers its address, which the product sends the person to. The person's own wallet in the personal context; an organization's, which its owners and admins add to, in an organization's. The amount is rounded down to whole cents and is at least the wallet read's `top_up.min_micro`; what it adds is fixed when the page opens, under the spread in force then. The page returns the person to `success_url` once they paid and to `cancel_url` when they leave without paying, each an address of a Latere product. The credit arrives once the payment processor confirms the payment, usually within a minute of the return, and each payment adds credit once. A page left unpaid adds nothing, and two requests open two pages.

        Parameters
        ----------
        amount_micro : int
            What the person pays, in micro-USD.

        cancel_url : str
            Where the payment page sends the person when they leave without paying, on the origin of a Latere product.

        success_url : str
            Where the payment page sends the person once they paid: an absolute address on the origin of a Latere product.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Checkout
            The payment page.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.wallet.start_checkout(
            amount_micro=10000000,
            cancel_url="https://chat.latere.ai/",
            success_url="https://chat.latere.ai/?credit=added",
        )
        """
        _response = self._raw_client.start_checkout(
            amount_micro=amount_micro, cancel_url=cancel_url, success_url=success_url, request_options=request_options
        )
        return _response.data

    def read_forecast(
        self, *, tz: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Forecast:
        """
        What the caller will have spent by the end of the calendar month in their time zone, and whether their credit lasts that long. Their own conversations are expected to cost their average a day over the last 28 days, and each trigger of theirs is simulated run by run to the month's end: a schedule at its fire times, a trigger on events at its runs a day over the last 28 days, a follow-up at its time, each run at the mean cost of its latest five. A run is skipped where the trigger's weekly allowance is at or past over the 7 days before it, and where the proactive pool is spent then, the pool being today's share of the credit left at that moment and the week's proactive spend; with no credit left, nothing priced runs. A follow-up in a conversation the person started is billed as their own spending, so it is counted in their half (`half` is `person_led`); one in a conversation another trigger started is inside that trigger's month (`counted_in`). For every day ahead, `expected_proactive_micro` is the expected cost of the items whose `half` is `proactive` and that name no `counted_in`, so those items' months and `unlisted_proactive_micro` add up to the proactive half. The pause of every trigger at once is not applied. The days are the zone's; each hour of spending is counted on the day its start falls on there. The personal context only.

        Parameters
        ----------
        tz : typing.Optional[str]
            The IANA time zone the month is read in, such as `Europe/Berlin`: the zone the person's schedules run in. UTC when absent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Forecast
            The month's forecast.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.wallet.read_forecast()
        """
        _response = self._raw_client.read_forecast(tz=tz, request_options=request_options)
        return _response.data

    def read_spend(
        self, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Spend:
        """
        The caller's spending by day, and where their share for proactive work stands. Proactive work is what runs with nobody watching, counted here by session: what a session a trigger's firing started spends is proactive, and what a session the person started spends is theirs, a turn a wake begins in it included. Each entry of `days` is a UTC day, oldest first and today last, in micro-USD. A share of the person's credit goes to proactive work: `share_bps` is a fifth until the person has spent for 28 days, and then moves once a week halfway toward one less the part of their credit they spent themselves over the last 28 days, between a twentieth and a half. `pool_micro` is that share of `spendable_micro` and `proactive_week_micro`, what proactive work spent in the last 7 days, so what it spent does not shrink its own pool. Once the week's proactive spend reaches the pool, a trigger's firing and a wake start nothing (`proactive_share_spent`) until the oldest spend leaves the 7 days, and a trigger an agent proposes names a weekly allowance no larger than the pool. Spending reaches this read a few minutes after the turn that spent it. Reading it may move the share, when its week is due. The personal context only.

        Parameters
        ----------
        days : typing.Optional[int]
            How many UTC days to answer, today's included: 1 to 90, 28 when absent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Spend
            The spending and the share.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.wallet.read_spend()
        """
        _response = self._raw_client.read_spend(days=days, request_options=request_options)
        return _response.data


class AsyncWalletClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWalletClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWalletClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWalletClient
        """
        return self._raw_client

    async def read_wallet(self, *, request_options: typing.Optional[RequestOptions] = None) -> Wallet:
        """
        The wallet of the caller's context, which every turn priced above zero is charged to: its state, the credit left, whether it has ever held bought credit, the person's next recurring grant, and what adding credit takes where the caller may add it, or, for an organization that pays after it spends, when its monthly limit opens again. A member of an organization reads the state alone, and that date. The read posts no recurring grant.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Wallet
            The wallet.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.wallet.read_wallet()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_wallet(request_options=request_options)
        return _response.data

    async def start_checkout(
        self,
        *,
        amount_micro: int,
        cancel_url: str,
        success_url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Checkout:
        """
        Opens a payment page for credit in the wallet of the caller's context and answers its address, which the product sends the person to. The person's own wallet in the personal context; an organization's, which its owners and admins add to, in an organization's. The amount is rounded down to whole cents and is at least the wallet read's `top_up.min_micro`; what it adds is fixed when the page opens, under the spread in force then. The page returns the person to `success_url` once they paid and to `cancel_url` when they leave without paying, each an address of a Latere product. The credit arrives once the payment processor confirms the payment, usually within a minute of the return, and each payment adds credit once. A page left unpaid adds nothing, and two requests open two pages.

        Parameters
        ----------
        amount_micro : int
            What the person pays, in micro-USD.

        cancel_url : str
            Where the payment page sends the person when they leave without paying, on the origin of a Latere product.

        success_url : str
            Where the payment page sends the person once they paid: an absolute address on the origin of a Latere product.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Checkout
            The payment page.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.wallet.start_checkout(
                amount_micro=10000000,
                cancel_url="https://chat.latere.ai/",
                success_url="https://chat.latere.ai/?credit=added",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_checkout(
            amount_micro=amount_micro, cancel_url=cancel_url, success_url=success_url, request_options=request_options
        )
        return _response.data

    async def read_forecast(
        self, *, tz: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Forecast:
        """
        What the caller will have spent by the end of the calendar month in their time zone, and whether their credit lasts that long. Their own conversations are expected to cost their average a day over the last 28 days, and each trigger of theirs is simulated run by run to the month's end: a schedule at its fire times, a trigger on events at its runs a day over the last 28 days, a follow-up at its time, each run at the mean cost of its latest five. A run is skipped where the trigger's weekly allowance is at or past over the 7 days before it, and where the proactive pool is spent then, the pool being today's share of the credit left at that moment and the week's proactive spend; with no credit left, nothing priced runs. A follow-up in a conversation the person started is billed as their own spending, so it is counted in their half (`half` is `person_led`); one in a conversation another trigger started is inside that trigger's month (`counted_in`). For every day ahead, `expected_proactive_micro` is the expected cost of the items whose `half` is `proactive` and that name no `counted_in`, so those items' months and `unlisted_proactive_micro` add up to the proactive half. The pause of every trigger at once is not applied. The days are the zone's; each hour of spending is counted on the day its start falls on there. The personal context only.

        Parameters
        ----------
        tz : typing.Optional[str]
            The IANA time zone the month is read in, such as `Europe/Berlin`: the zone the person's schedules run in. UTC when absent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Forecast
            The month's forecast.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.wallet.read_forecast()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_forecast(tz=tz, request_options=request_options)
        return _response.data

    async def read_spend(
        self, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Spend:
        """
        The caller's spending by day, and where their share for proactive work stands. Proactive work is what runs with nobody watching, counted here by session: what a session a trigger's firing started spends is proactive, and what a session the person started spends is theirs, a turn a wake begins in it included. Each entry of `days` is a UTC day, oldest first and today last, in micro-USD. A share of the person's credit goes to proactive work: `share_bps` is a fifth until the person has spent for 28 days, and then moves once a week halfway toward one less the part of their credit they spent themselves over the last 28 days, between a twentieth and a half. `pool_micro` is that share of `spendable_micro` and `proactive_week_micro`, what proactive work spent in the last 7 days, so what it spent does not shrink its own pool. Once the week's proactive spend reaches the pool, a trigger's firing and a wake start nothing (`proactive_share_spent`) until the oldest spend leaves the 7 days, and a trigger an agent proposes names a weekly allowance no larger than the pool. Spending reaches this read a few minutes after the turn that spent it. Reading it may move the share, when its week is due. The personal context only.

        Parameters
        ----------
        days : typing.Optional[int]
            How many UTC days to answer, today's included: 1 to 90, 28 when absent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Spend
            The spending and the share.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.wallet.read_spend()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_spend(days=days, request_options=request_options)
        return _response.data
