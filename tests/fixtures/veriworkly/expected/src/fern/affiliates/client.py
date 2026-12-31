

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.affiliate_click_response import AffiliateClickResponse
from ..types.affiliate_dashboard_response import AffiliateDashboardResponse
from ..types.affiliate_leaderboard_response import AffiliateLeaderboardResponse
from ..types.affiliate_referral_response import AffiliateReferralResponse
from ..types.affiliate_withdrawal_response import AffiliateWithdrawalResponse
from .raw_client import AsyncRawAffiliatesClient, RawAffiliatesClient
from .types.get_affiliate_leaderboard_request_period import GetAffiliateLeaderboardRequestPeriod


OMIT = typing.cast(typing.Any, ...)


class AffiliatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAffiliatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAffiliatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAffiliatesClient
        """
        return self._raw_client

    def track_affiliate_click(
        self,
        *,
        code: str,
        referrer_host: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AffiliateClickResponse:
        """
        Public, unauthenticated endpoint. Records a click against an affiliate's referral code.
        Entire affiliate program is gated behind a feature flag (`config.growth.affiliateProgramEnabled`)
        that defaults off in production until explicitly enabled — every route in this group,
        including this one, returns `503` while the flag is off.

        Parameters
        ----------
        code : str

        referrer_host : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AffiliateClickResponse
            Click tracked successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.affiliates.track_affiliate_click(
            code="jane-doe1",
        )
        """
        _response = self._raw_client.track_affiliate_click(
            code=code, referrer_host=referrer_host, request_options=request_options
        )
        return _response.data

    def get_affiliate_leaderboard(
        self,
        *,
        period: typing.Optional[GetAffiliateLeaderboardRequestPeriod] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AffiliateLeaderboardResponse:
        """
        Public, unauthenticated endpoint. Top 50 affiliates ranked by commission earnings, for the current calendar month or all-time.

        Parameters
        ----------
        period : typing.Optional[GetAffiliateLeaderboardRequestPeriod]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AffiliateLeaderboardResponse
            Leaderboard fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.affiliates.get_affiliate_leaderboard()
        """
        _response = self._raw_client.get_affiliate_leaderboard(period=period, request_options=request_options)
        return _response.data

    def get_my_affiliate_dashboard(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AffiliateDashboardResponse:
        """
        Returns the caller's affiliate status, tier, wallet, clicks, referrals, commissions, and withdrawal history. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AffiliateDashboardResponse
            Dashboard fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.affiliates.get_my_affiliate_dashboard()
        """
        _response = self._raw_client.get_my_affiliate_dashboard(request_options=request_options)
        return _response.data

    def enroll_as_affiliate(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AffiliateDashboardResponse:
        """
        Enrolls the caller in the affiliate program, generating a unique referral code. Idempotent — calling this again while already enrolled just returns the current dashboard. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AffiliateDashboardResponse
            Enrolled successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.affiliates.enroll_as_affiliate()
        """
        _response = self._raw_client.enroll_as_affiliate(request_options=request_options)
        return _response.data

    def apply_affiliate_referral(
        self, *, code: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AffiliateReferralResponse:
        """
        Attaches another affiliate's referral code to the caller's account. Self-referrals are rejected, and each account may only apply one referral code, ever. Session-authenticated only.

        Parameters
        ----------
        code : str
            Another affiliate's code. Self-referrals are rejected.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AffiliateReferralResponse
            Referral applied successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.affiliates.apply_affiliate_referral(
            code="code",
        )
        """
        _response = self._raw_client.apply_affiliate_referral(code=code, request_options=request_options)
        return _response.data

    def request_affiliate_withdrawal(
        self, *, amount_cents: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AffiliateWithdrawalResponse:
        """
        Requests a payout of available affiliate commission balance (minimum $25 / 2,500 cents).
        Payouts are reviewed and marked paid manually by an admin out-of-band (bank transfer, PayPal,
        etc) — Dodo Payments only exposes a read-only settlements API, not an outbound transfer API,
        so this cannot be automated end-to-end yet. Session-authenticated only.

        Parameters
        ----------
        amount_cents : int
            Minimum withdrawal is 2,500 cents ($25).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AffiliateWithdrawalResponse
            Withdrawal requested successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.affiliates.request_affiliate_withdrawal(
            amount_cents=5000,
        )
        """
        _response = self._raw_client.request_affiliate_withdrawal(
            amount_cents=amount_cents, request_options=request_options
        )
        return _response.data


class AsyncAffiliatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAffiliatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAffiliatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAffiliatesClient
        """
        return self._raw_client

    async def track_affiliate_click(
        self,
        *,
        code: str,
        referrer_host: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AffiliateClickResponse:
        """
        Public, unauthenticated endpoint. Records a click against an affiliate's referral code.
        Entire affiliate program is gated behind a feature flag (`config.growth.affiliateProgramEnabled`)
        that defaults off in production until explicitly enabled — every route in this group,
        including this one, returns `503` while the flag is off.

        Parameters
        ----------
        code : str

        referrer_host : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AffiliateClickResponse
            Click tracked successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.affiliates.track_affiliate_click(
                code="jane-doe1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.track_affiliate_click(
            code=code, referrer_host=referrer_host, request_options=request_options
        )
        return _response.data

    async def get_affiliate_leaderboard(
        self,
        *,
        period: typing.Optional[GetAffiliateLeaderboardRequestPeriod] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AffiliateLeaderboardResponse:
        """
        Public, unauthenticated endpoint. Top 50 affiliates ranked by commission earnings, for the current calendar month or all-time.

        Parameters
        ----------
        period : typing.Optional[GetAffiliateLeaderboardRequestPeriod]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AffiliateLeaderboardResponse
            Leaderboard fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.affiliates.get_affiliate_leaderboard()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_affiliate_leaderboard(period=period, request_options=request_options)
        return _response.data

    async def get_my_affiliate_dashboard(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AffiliateDashboardResponse:
        """
        Returns the caller's affiliate status, tier, wallet, clicks, referrals, commissions, and withdrawal history. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AffiliateDashboardResponse
            Dashboard fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.affiliates.get_my_affiliate_dashboard()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_my_affiliate_dashboard(request_options=request_options)
        return _response.data

    async def enroll_as_affiliate(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AffiliateDashboardResponse:
        """
        Enrolls the caller in the affiliate program, generating a unique referral code. Idempotent — calling this again while already enrolled just returns the current dashboard. Session-authenticated only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AffiliateDashboardResponse
            Enrolled successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.affiliates.enroll_as_affiliate()


        asyncio.run(main())
        """
        _response = await self._raw_client.enroll_as_affiliate(request_options=request_options)
        return _response.data

    async def apply_affiliate_referral(
        self, *, code: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AffiliateReferralResponse:
        """
        Attaches another affiliate's referral code to the caller's account. Self-referrals are rejected, and each account may only apply one referral code, ever. Session-authenticated only.

        Parameters
        ----------
        code : str
            Another affiliate's code. Self-referrals are rejected.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AffiliateReferralResponse
            Referral applied successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.affiliates.apply_affiliate_referral(
                code="code",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.apply_affiliate_referral(code=code, request_options=request_options)
        return _response.data

    async def request_affiliate_withdrawal(
        self, *, amount_cents: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AffiliateWithdrawalResponse:
        """
        Requests a payout of available affiliate commission balance (minimum $25 / 2,500 cents).
        Payouts are reviewed and marked paid manually by an admin out-of-band (bank transfer, PayPal,
        etc) — Dodo Payments only exposes a read-only settlements API, not an outbound transfer API,
        so this cannot be automated end-to-end yet. Session-authenticated only.

        Parameters
        ----------
        amount_cents : int
            Minimum withdrawal is 2,500 cents ($25).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AffiliateWithdrawalResponse
            Withdrawal requested successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.affiliates.request_affiliate_withdrawal(
                amount_cents=5000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.request_affiliate_withdrawal(
            amount_cents=amount_cents, request_options=request_options
        )
        return _response.data
