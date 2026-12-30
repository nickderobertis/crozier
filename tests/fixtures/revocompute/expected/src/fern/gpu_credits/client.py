

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.gpu_credit_reconciliation import GpuCreditReconciliation
from ..types.gpu_credit_reset_all_result import GpuCreditResetAllResult
from ..types.gpu_credit_reset_result import GpuCreditResetResult
from ..types.gpu_credit_summary import GpuCreditSummary
from .raw_client import AsyncRawGpuCreditsClient, RawGpuCreditsClient


OMIT = typing.cast(typing.Any, ...)


class GpuCreditsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGpuCreditsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGpuCreditsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGpuCreditsClient
        """
        return self._raw_client

    def get_current_gpu_credit(self, *, request_options: typing.Optional[RequestOptions] = None) -> GpuCreditSummary:
        """
        Credits reset to the monthly grant at each UTC calendar-month boundary with no rollover. One credit is 60 GPU-seconds. Queue and CPU time are not charged.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GpuCreditSummary
            Current user's monthly balance and immutable entries

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.gpu_credits.get_current_gpu_credit()
        """
        _response = self._raw_client.get_current_gpu_credit(request_options=request_options)
        return _response.data

    def admin_get_user_gpu_credit(
        self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GpuCreditSummary:
        """
        Parameters
        ----------
        user_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GpuCreditSummary
            Current balance and immutable entries

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.gpu_credits.admin_get_user_gpu_credit(
            user_id=1,
        )
        """
        _response = self._raw_client.admin_get_user_gpu_credit(user_id, request_options=request_options)
        return _response.data

    def admin_adjust_user_gpu_credit(
        self,
        user_id: int,
        *,
        gpu_seconds: int,
        reason: str,
        idempotency_key: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Adds a compensating ledger entry. Existing grants, usage, and adjustments cannot be edited or deleted. Identical retries reuse the original entry.

        Parameters
        ----------
        user_id : int

        gpu_seconds : int

        reason : str

        idempotency_key : str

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
        client.gpu_credits.admin_adjust_user_gpu_credit(
            user_id=1,
            gpu_seconds=1,
            reason="reason",
            idempotency_key="idempotency_key",
        )
        """
        _response = self._raw_client.admin_adjust_user_gpu_credit(
            user_id,
            gpu_seconds=gpu_seconds,
            reason=reason,
            idempotency_key=idempotency_key,
            request_options=request_options,
        )
        return _response.data

    def admin_set_user_gpu_allowance(
        self,
        user_id: int,
        *,
        monthly_gpu_seconds: int,
        idempotency_key: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates the future grant policy and appends an immutable delta for the current UTC month. Identical retries reuse the original entry.

        Parameters
        ----------
        user_id : int

        monthly_gpu_seconds : int

        idempotency_key : str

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
        client.gpu_credits.admin_set_user_gpu_allowance(
            user_id=1,
            monthly_gpu_seconds=1,
            idempotency_key="idempotency_key",
        )
        """
        _response = self._raw_client.admin_set_user_gpu_allowance(
            user_id,
            monthly_gpu_seconds=monthly_gpu_seconds,
            idempotency_key=idempotency_key,
            request_options=request_options,
        )
        return _response.data

    def admin_reset_user_gpu_credit(
        self,
        user_id: int,
        *,
        reason: str,
        idempotency_key: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GpuCreditResetResult:
        """
        Appends one `admin_reset` ledger entry so the user's current-period remaining balance equals their effective monthly allowance (in either direction). Usage and prior adjustments are never modified or deleted, and GPU permission is unchanged. An already-at-allowance balance reports changed=false and appends a durable zero-value marker that reserves the idempotency key. Identical retries reuse the original entry.

        Parameters
        ----------
        user_id : int

        reason : str

        idempotency_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GpuCreditResetResult
            Reset appended, no-op reported, or identical retry resolved

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.gpu_credits.admin_reset_user_gpu_credit(
            user_id=1,
            reason="reason",
            idempotency_key="idempotency_key",
        )
        """
        _response = self._raw_client.admin_reset_user_gpu_credit(
            user_id, reason=reason, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    def admin_reset_all_gpu_credits(
        self, *, reason: str, idempotency_key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GpuCreditResetAllResult:
        """
        Applies the reset independently to every current non-deleted account, respecting per-user allowance overrides and leaving GPU permission unchanged. All per-user entries are written in one transaction and share one batch identifier; identical retries append nothing.

        Parameters
        ----------
        reason : str

        idempotency_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GpuCreditResetAllResult
            Batch reset summary

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.gpu_credits.admin_reset_all_gpu_credits(
            reason="reason",
            idempotency_key="idempotency_key",
        )
        """
        _response = self._raw_client.admin_reset_all_gpu_credits(
            reason=reason, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    def admin_get_gpu_credit_reconciliation(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GpuCreditReconciliation:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GpuCreditReconciliation
            Unsettled GPU allocation evidence

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.gpu_credits.admin_get_gpu_credit_reconciliation()
        """
        _response = self._raw_client.admin_get_gpu_credit_reconciliation(request_options=request_options)
        return _response.data

    def admin_reconcile_gpu_credit_usage(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GpuCreditReconciliation:
        """
        Settles a lost GPU finish callback with one best-effort `scontrol show job <jobid>` query. Terminal controller state plus a trustworthy runtime settles usage; anything ambiguous is marked for review. No `sacct`/SlurmDBD accounting dependency.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GpuCreditReconciliation
            Reconciliation result and remaining unsettled allocations

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.gpu_credits.admin_reconcile_gpu_credit_usage()
        """
        _response = self._raw_client.admin_reconcile_gpu_credit_usage(request_options=request_options)
        return _response.data


class AsyncGpuCreditsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGpuCreditsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGpuCreditsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGpuCreditsClient
        """
        return self._raw_client

    async def get_current_gpu_credit(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GpuCreditSummary:
        """
        Credits reset to the monthly grant at each UTC calendar-month boundary with no rollover. One credit is 60 GPU-seconds. Queue and CPU time are not charged.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GpuCreditSummary
            Current user's monthly balance and immutable entries

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gpu_credits.get_current_gpu_credit()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_gpu_credit(request_options=request_options)
        return _response.data

    async def admin_get_user_gpu_credit(
        self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GpuCreditSummary:
        """
        Parameters
        ----------
        user_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GpuCreditSummary
            Current balance and immutable entries

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gpu_credits.admin_get_user_gpu_credit(
                user_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_get_user_gpu_credit(user_id, request_options=request_options)
        return _response.data

    async def admin_adjust_user_gpu_credit(
        self,
        user_id: int,
        *,
        gpu_seconds: int,
        reason: str,
        idempotency_key: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Adds a compensating ledger entry. Existing grants, usage, and adjustments cannot be edited or deleted. Identical retries reuse the original entry.

        Parameters
        ----------
        user_id : int

        gpu_seconds : int

        reason : str

        idempotency_key : str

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
            await client.gpu_credits.admin_adjust_user_gpu_credit(
                user_id=1,
                gpu_seconds=1,
                reason="reason",
                idempotency_key="idempotency_key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_adjust_user_gpu_credit(
            user_id,
            gpu_seconds=gpu_seconds,
            reason=reason,
            idempotency_key=idempotency_key,
            request_options=request_options,
        )
        return _response.data

    async def admin_set_user_gpu_allowance(
        self,
        user_id: int,
        *,
        monthly_gpu_seconds: int,
        idempotency_key: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates the future grant policy and appends an immutable delta for the current UTC month. Identical retries reuse the original entry.

        Parameters
        ----------
        user_id : int

        monthly_gpu_seconds : int

        idempotency_key : str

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
            await client.gpu_credits.admin_set_user_gpu_allowance(
                user_id=1,
                monthly_gpu_seconds=1,
                idempotency_key="idempotency_key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_set_user_gpu_allowance(
            user_id,
            monthly_gpu_seconds=monthly_gpu_seconds,
            idempotency_key=idempotency_key,
            request_options=request_options,
        )
        return _response.data

    async def admin_reset_user_gpu_credit(
        self,
        user_id: int,
        *,
        reason: str,
        idempotency_key: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GpuCreditResetResult:
        """
        Appends one `admin_reset` ledger entry so the user's current-period remaining balance equals their effective monthly allowance (in either direction). Usage and prior adjustments are never modified or deleted, and GPU permission is unchanged. An already-at-allowance balance reports changed=false and appends a durable zero-value marker that reserves the idempotency key. Identical retries reuse the original entry.

        Parameters
        ----------
        user_id : int

        reason : str

        idempotency_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GpuCreditResetResult
            Reset appended, no-op reported, or identical retry resolved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gpu_credits.admin_reset_user_gpu_credit(
                user_id=1,
                reason="reason",
                idempotency_key="idempotency_key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_reset_user_gpu_credit(
            user_id, reason=reason, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    async def admin_reset_all_gpu_credits(
        self, *, reason: str, idempotency_key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GpuCreditResetAllResult:
        """
        Applies the reset independently to every current non-deleted account, respecting per-user allowance overrides and leaving GPU permission unchanged. All per-user entries are written in one transaction and share one batch identifier; identical retries append nothing.

        Parameters
        ----------
        reason : str

        idempotency_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GpuCreditResetAllResult
            Batch reset summary

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gpu_credits.admin_reset_all_gpu_credits(
                reason="reason",
                idempotency_key="idempotency_key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_reset_all_gpu_credits(
            reason=reason, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    async def admin_get_gpu_credit_reconciliation(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GpuCreditReconciliation:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GpuCreditReconciliation
            Unsettled GPU allocation evidence

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gpu_credits.admin_get_gpu_credit_reconciliation()


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_get_gpu_credit_reconciliation(request_options=request_options)
        return _response.data

    async def admin_reconcile_gpu_credit_usage(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GpuCreditReconciliation:
        """
        Settles a lost GPU finish callback with one best-effort `scontrol show job <jobid>` query. Terminal controller state plus a trustworthy runtime settles usage; anything ambiguous is marked for review. No `sacct`/SlurmDBD accounting dependency.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GpuCreditReconciliation
            Reconciliation result and remaining unsettled allocations

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gpu_credits.admin_reconcile_gpu_credit_usage()


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_reconcile_gpu_credit_usage(request_options=request_options)
        return _response.data
