

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDepositsClient, RawDepositsClient
from .types.deposits_cancel_response import DepositsCancelResponse
from .types.deposits_capture_response import DepositsCaptureResponse
from .types.deposits_create_response import DepositsCreateResponse
from .types.deposits_delete_response import DepositsDeleteResponse
from .types.deposits_get_capture_response import DepositsGetCaptureResponse
from .types.deposits_get_payment_method_response import DepositsGetPaymentMethodResponse
from .types.deposits_list_request_include_counts import DepositsListRequestIncludeCounts
from .types.deposits_list_request_sort_by import DepositsListRequestSortBy
from .types.deposits_list_request_sort_order import DepositsListRequestSortOrder
from .types.deposits_list_request_status_item import DepositsListRequestStatusItem
from .types.deposits_list_response import DepositsListResponse
from .types.deposits_retrieve_response import DepositsRetrieveResponse
from .types.deposits_send_deposit_mail_response import DepositsSendDepositMailResponse
from .types.deposits_send_emails_response import DepositsSendEmailsResponse
from .types.deposits_update_request_action import DepositsUpdateRequestAction
from .types.deposits_update_response import DepositsUpdateResponse


OMIT = typing.cast(typing.Any, ...)


class DepositsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDepositsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDepositsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDepositsClient
        """
        return self._raw_client

    def list(
        self,
        *,
        account_id: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort_by: typing.Optional[DepositsListRequestSortBy] = None,
        sort_order: typing.Optional[DepositsListRequestSortOrder] = None,
        status: typing.Optional[
            typing.Union[DepositsListRequestStatusItem, typing.Sequence[DepositsListRequestStatusItem]]
        ] = None,
        client_id: typing.Optional[str] = None,
        amount_min: typing.Optional[float] = None,
        amount_max: typing.Optional[float] = None,
        start_at_from: typing.Optional[str] = None,
        start_at_to: typing.Optional[str] = None,
        expires_at_from: typing.Optional[str] = None,
        expires_at_to: typing.Optional[str] = None,
        include_counts: typing.Optional[DepositsListRequestIncludeCounts] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DepositsListResponse:
        """
        Lists deposits across **all active** rental operator accounts linked to your partner.

        Pass **`account_id`** to return only deposits for that single linked rental operator account.

        Repeat query parameter **`status`** to filter by several statuses (e.g. `?status=pending&status=active`).

        When `include_counts=true` **and** `account_id` is set, the response includes per-status counts for that account.

        Parameters
        ----------
        account_id : typing.Optional[str]
            When set, only deposits for this linked rental operator account (`account_id`)

        page : typing.Optional[int]
            Page number (1-based)

        limit : typing.Optional[int]
            Items per page (max 100)

        sort_by : typing.Optional[DepositsListRequestSortBy]
            Field to sort deposit results by

        sort_order : typing.Optional[DepositsListRequestSortOrder]
            Sort direction: ascending or descending

        status : typing.Optional[typing.Union[DepositsListRequestStatusItem, typing.Sequence[DepositsListRequestStatusItem]]]
            Repeat `status` to filter by multiple deposit statuses

        client_id : typing.Optional[str]
            Filter deposits assigned to this client id

        amount_min : typing.Optional[float]
            Minimum deposit amount in euros (inclusive)

        amount_max : typing.Optional[float]
            Maximum deposit amount in euros (inclusive)

        start_at_from : typing.Optional[str]
            Filter: contract/start date on or after (ISO 8601)

        start_at_to : typing.Optional[str]
            Filter: contract/start date on or before (ISO 8601)

        expires_at_from : typing.Optional[str]
            Filter: expiry date on or after (ISO 8601)

        expires_at_to : typing.Optional[str]
            Filter: expiry date on or before (ISO 8601)

        include_counts : typing.Optional[DepositsListRequestIncludeCounts]
            When `true` or `1`, include per-status counts (requires `account_id`)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsListResponse
            Paginated list (`items` + `total`; optional `counts`)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.deposits.list()
        """
        _response = self._raw_client.list(
            account_id=account_id,
            page=page,
            limit=limit,
            sort_by=sort_by,
            sort_order=sort_order,
            status=status,
            client_id=client_id,
            amount_min=amount_min,
            amount_max=amount_max,
            start_at_from=start_at_from,
            start_at_to=start_at_to,
            expires_at_from=expires_at_from,
            expires_at_to=expires_at_to,
            include_counts=include_counts,
            request_options=request_options,
        )
        return _response.data

    def create(
        self,
        *,
        account_id: str,
        amount: float,
        rental_contract: str,
        contract_start_at: str,
        contract_end_at: str,
        idempotency_key: typing.Optional[str] = None,
        client_id: typing.Optional[str] = OMIT,
        inline_redirect: typing.Optional[bool] = OMIT,
        return_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DepositsCreateResponse:
        """
        Creates a deposit on behalf of a linked rental operator (`account_id`). Optionally set `client_id` to attach an existing client from the same rental operator account.

        **Inline redirect:** set `inline_redirect: true` and `return_url` to receive `deposit_url` and send the tenant straight to Gando. Same redirect query parameters as the rental operator API: `caution_id`, `caution_status`.

        **Idempotency-Key:** optional UUID v4 header; replays return the same **201** and `data.id` within 24h when the body is unchanged.

        See the **Accounts** tag description for authentication details and curl/fetch examples.

        Parameters
        ----------
        account_id : str
            Rental operator account id. Must be actively linked to your partner.

        amount : float
            Deposit amount in euros (70–2500, same rules as the rental operator API)

        rental_contract : str
            Your rental contract or booking reference for reconciliation

        contract_start_at : str
            Contract start date (ISO 8601 or parseable date string)

        contract_end_at : str
            Contract end date. Must be on or after `contract_start_at`

        idempotency_key : typing.Optional[str]
            Optional UUID v4 for request deduplication (24h). Same key + same body replays the cached response; same key + different body returns 409 `idempotency_key_conflict`.

        client_id : typing.Optional[str]
            Optional client id from `POST /api/partner/clients` on the same rental operator account

        inline_redirect : typing.Optional[bool]
            When true, response includes `deposit_url` for immediate tenant redirect

        return_url : typing.Optional[str]
            HTTPS return URL (localhost allowed). Required with inline checkout; Gando appends `caution_id` and `caution_status` query params

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsCreateResponse
            Deposit created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.deposits.create(
            account_id="acc_7k2m9x",
            amount=800.0,
            rental_contract="CTR-2026-0421",
            contract_start_at="2026-06-01T10:00:00.000Z",
            contract_end_at="2026-06-15T18:00:00.000Z",
            client_id="cli_9f3k2a",
            inline_redirect=True,
            return_url="https://partner.example.com/deposits/return",
        )
        """
        _response = self._raw_client.create(
            account_id=account_id,
            amount=amount,
            rental_contract=rental_contract,
            contract_start_at=contract_start_at,
            contract_end_at=contract_end_at,
            idempotency_key=idempotency_key,
            client_id=client_id,
            inline_redirect=inline_redirect,
            return_url=return_url,
            request_options=request_options,
        )
        return _response.data

    def retrieve(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> DepositsRetrieveResponse:
        """
        Returns the same deposit shape as the rental operator API (`CautionItem` fields). Deposit must belong to a linked rental operator.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsRetrieveResponse
            Deposit details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.deposits.retrieve(
            id="id",
        )
        """
        _response = self._raw_client.retrieve(id, request_options=request_options)
        return _response.data

    def delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> DepositsDeleteResponse:
        """
        Same semantics as rental-operator delete: remove when allowed, otherwise archive. Response uses top-level **`message`** (`Deleted` or `Archived`), not `data`.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsDeleteResponse
            Deleted or archived

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.deposits.delete(
            id="id",
        )
        """
        _response = self._raw_client.delete(id, request_options=request_options)
        return _response.data

    def update(
        self,
        id: str,
        *,
        client_id: typing.Optional[str] = OMIT,
        action: typing.Optional[DepositsUpdateRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DepositsUpdateResponse:
        """
        Exactly one of:
        - `client_id` — reassign client (must belong to the deposit's rental operator account)
        - `action: "cancel"` — void the in-flight deposit payment and set status to `cancelled`

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        client_id : typing.Optional[str]
            Reassign deposit to another client on the same rental operator account

        action : typing.Optional[DepositsUpdateRequestAction]
            Void the in-flight deposit payment and set status to `cancelled` (not the same as POST …/cancel which closes an active deposit)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsUpdateResponse
            Updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.deposits.update(
            id="id",
            client_id="cli_9f3k2a",
        )
        """
        _response = self._raw_client.update(id, client_id=client_id, action=action, request_options=request_options)
        return _response.data

    def getcapture(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DepositsGetCaptureResponse:
        """
        Prefers the latest **paid** capture; if none, returns the most recent capture of any status. **404** when no capture exists yet.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsGetCaptureResponse
            Capture summary

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.deposits.getcapture(
            id="id",
        )
        """
        _response = self._raw_client.getcapture(id, request_options=request_options)
        return _response.data

    def capture(
        self,
        id: str,
        *,
        amount: int,
        idempotency_key: typing.Optional[str] = None,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DepositsCaptureResponse:
        """
        Charge the tenant card for the given amount in **cents** (min 1000). Requires a payment method on the deposit and capture-ready payout configuration on the linked rental operator's Gando account.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        amount : int
            Amount to capture in EUR cents (minimum 1000 = €10.00)

        idempotency_key : typing.Optional[str]
            Optional UUID v4 for request deduplication (24h). Same key + same body replays the cached response; same key + different body returns 409 `idempotency_key_conflict`.

        reason : typing.Optional[str]
            Optional reason shown in capture records and reporting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsCaptureResponse
            Capture processed (check `status` for outcome)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.deposits.capture(
            id="id",
            amount=50000,
            reason="Vehicle damage — bumper scratch",
        )
        """
        _response = self._raw_client.capture(
            id, amount=amount, idempotency_key=idempotency_key, reason=reason, request_options=request_options
        )
        return _response.data

    def sendemails(
        self, id: str, *, emails: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> DepositsSendEmailsResponse:
        """
        Sends the deposit completion link to each address. Per-recipient success is returned in `results`; failed sends do not fail the whole request.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        emails : typing.Sequence[str]
            Recipient email addresses for the deposit completion link

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsSendEmailsResponse
            Attempted sends

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.deposits.sendemails(
            id="id",
            emails=["tenant@example.com", "tenant.spouse@example.com"],
        )
        """
        _response = self._raw_client.sendemails(id, emails=emails, request_options=request_options)
        return _response.data

    def senddepositmail(
        self, id: str, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DepositsSendDepositMailResponse:
        """
        Single-recipient variant of `/email`. Returns provider `messageId` when available.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        email : str
            Single recipient for the deposit completion link

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsSendDepositMailResponse
            Send result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.deposits.senddepositmail(
            id="id",
            email="tenant@example.com",
        )
        """
        _response = self._raw_client.senddepositmail(id, email=email, request_options=request_options)
        return _response.data

    def cancel(
        self,
        id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DepositsCancelResponse:
        """
        Sets the deposit status to `close` (end-of-contract closure) and may send the closed-caution email. **Different from** `PATCH …` with `action: cancel` which voids the in-flight deposit payment and sets status to `cancelled`.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        idempotency_key : typing.Optional[str]
            Optional UUID v4 for request deduplication (24h). Same key + same body replays the cached response; same key + different body returns 409 `idempotency_key_conflict`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsCancelResponse
            Closed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.deposits.cancel(
            id="id",
        )
        """
        _response = self._raw_client.cancel(id, idempotency_key=idempotency_key, request_options=request_options)
        return _response.data

    def getpaymentmethod(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DepositsGetPaymentMethodResponse:
        """
        Requires payment processing to be configured and a saved payment method on the deposit.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsGetPaymentMethodResponse
            Masked PAN / brand

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.deposits.getpaymentmethod(
            id="id",
        )
        """
        _response = self._raw_client.getpaymentmethod(id, request_options=request_options)
        return _response.data

    def getpdf(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Iterator[bytes]:
        """
        Returns raw **application/pdf** bytes (not JSON).

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            PDF document

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.deposits.getpdf(
            id="id",
        )
        """
        with self._raw_client.getpdf(id, request_options=request_options) as r:
            yield from r.data


class AsyncDepositsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDepositsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDepositsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDepositsClient
        """
        return self._raw_client

    async def list(
        self,
        *,
        account_id: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort_by: typing.Optional[DepositsListRequestSortBy] = None,
        sort_order: typing.Optional[DepositsListRequestSortOrder] = None,
        status: typing.Optional[
            typing.Union[DepositsListRequestStatusItem, typing.Sequence[DepositsListRequestStatusItem]]
        ] = None,
        client_id: typing.Optional[str] = None,
        amount_min: typing.Optional[float] = None,
        amount_max: typing.Optional[float] = None,
        start_at_from: typing.Optional[str] = None,
        start_at_to: typing.Optional[str] = None,
        expires_at_from: typing.Optional[str] = None,
        expires_at_to: typing.Optional[str] = None,
        include_counts: typing.Optional[DepositsListRequestIncludeCounts] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DepositsListResponse:
        """
        Lists deposits across **all active** rental operator accounts linked to your partner.

        Pass **`account_id`** to return only deposits for that single linked rental operator account.

        Repeat query parameter **`status`** to filter by several statuses (e.g. `?status=pending&status=active`).

        When `include_counts=true` **and** `account_id` is set, the response includes per-status counts for that account.

        Parameters
        ----------
        account_id : typing.Optional[str]
            When set, only deposits for this linked rental operator account (`account_id`)

        page : typing.Optional[int]
            Page number (1-based)

        limit : typing.Optional[int]
            Items per page (max 100)

        sort_by : typing.Optional[DepositsListRequestSortBy]
            Field to sort deposit results by

        sort_order : typing.Optional[DepositsListRequestSortOrder]
            Sort direction: ascending or descending

        status : typing.Optional[typing.Union[DepositsListRequestStatusItem, typing.Sequence[DepositsListRequestStatusItem]]]
            Repeat `status` to filter by multiple deposit statuses

        client_id : typing.Optional[str]
            Filter deposits assigned to this client id

        amount_min : typing.Optional[float]
            Minimum deposit amount in euros (inclusive)

        amount_max : typing.Optional[float]
            Maximum deposit amount in euros (inclusive)

        start_at_from : typing.Optional[str]
            Filter: contract/start date on or after (ISO 8601)

        start_at_to : typing.Optional[str]
            Filter: contract/start date on or before (ISO 8601)

        expires_at_from : typing.Optional[str]
            Filter: expiry date on or after (ISO 8601)

        expires_at_to : typing.Optional[str]
            Filter: expiry date on or before (ISO 8601)

        include_counts : typing.Optional[DepositsListRequestIncludeCounts]
            When `true` or `1`, include per-status counts (requires `account_id`)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsListResponse
            Paginated list (`items` + `total`; optional `counts`)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.deposits.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(
            account_id=account_id,
            page=page,
            limit=limit,
            sort_by=sort_by,
            sort_order=sort_order,
            status=status,
            client_id=client_id,
            amount_min=amount_min,
            amount_max=amount_max,
            start_at_from=start_at_from,
            start_at_to=start_at_to,
            expires_at_from=expires_at_from,
            expires_at_to=expires_at_to,
            include_counts=include_counts,
            request_options=request_options,
        )
        return _response.data

    async def create(
        self,
        *,
        account_id: str,
        amount: float,
        rental_contract: str,
        contract_start_at: str,
        contract_end_at: str,
        idempotency_key: typing.Optional[str] = None,
        client_id: typing.Optional[str] = OMIT,
        inline_redirect: typing.Optional[bool] = OMIT,
        return_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DepositsCreateResponse:
        """
        Creates a deposit on behalf of a linked rental operator (`account_id`). Optionally set `client_id` to attach an existing client from the same rental operator account.

        **Inline redirect:** set `inline_redirect: true` and `return_url` to receive `deposit_url` and send the tenant straight to Gando. Same redirect query parameters as the rental operator API: `caution_id`, `caution_status`.

        **Idempotency-Key:** optional UUID v4 header; replays return the same **201** and `data.id` within 24h when the body is unchanged.

        See the **Accounts** tag description for authentication details and curl/fetch examples.

        Parameters
        ----------
        account_id : str
            Rental operator account id. Must be actively linked to your partner.

        amount : float
            Deposit amount in euros (70–2500, same rules as the rental operator API)

        rental_contract : str
            Your rental contract or booking reference for reconciliation

        contract_start_at : str
            Contract start date (ISO 8601 or parseable date string)

        contract_end_at : str
            Contract end date. Must be on or after `contract_start_at`

        idempotency_key : typing.Optional[str]
            Optional UUID v4 for request deduplication (24h). Same key + same body replays the cached response; same key + different body returns 409 `idempotency_key_conflict`.

        client_id : typing.Optional[str]
            Optional client id from `POST /api/partner/clients` on the same rental operator account

        inline_redirect : typing.Optional[bool]
            When true, response includes `deposit_url` for immediate tenant redirect

        return_url : typing.Optional[str]
            HTTPS return URL (localhost allowed). Required with inline checkout; Gando appends `caution_id` and `caution_status` query params

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsCreateResponse
            Deposit created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.deposits.create(
                account_id="acc_7k2m9x",
                amount=800.0,
                rental_contract="CTR-2026-0421",
                contract_start_at="2026-06-01T10:00:00.000Z",
                contract_end_at="2026-06-15T18:00:00.000Z",
                client_id="cli_9f3k2a",
                inline_redirect=True,
                return_url="https://partner.example.com/deposits/return",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            account_id=account_id,
            amount=amount,
            rental_contract=rental_contract,
            contract_start_at=contract_start_at,
            contract_end_at=contract_end_at,
            idempotency_key=idempotency_key,
            client_id=client_id,
            inline_redirect=inline_redirect,
            return_url=return_url,
            request_options=request_options,
        )
        return _response.data

    async def retrieve(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DepositsRetrieveResponse:
        """
        Returns the same deposit shape as the rental operator API (`CautionItem` fields). Deposit must belong to a linked rental operator.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsRetrieveResponse
            Deposit details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.deposits.retrieve(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve(id, request_options=request_options)
        return _response.data

    async def delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DepositsDeleteResponse:
        """
        Same semantics as rental-operator delete: remove when allowed, otherwise archive. Response uses top-level **`message`** (`Deleted` or `Archived`), not `data`.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsDeleteResponse
            Deleted or archived

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.deposits.delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(id, request_options=request_options)
        return _response.data

    async def update(
        self,
        id: str,
        *,
        client_id: typing.Optional[str] = OMIT,
        action: typing.Optional[DepositsUpdateRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DepositsUpdateResponse:
        """
        Exactly one of:
        - `client_id` — reassign client (must belong to the deposit's rental operator account)
        - `action: "cancel"` — void the in-flight deposit payment and set status to `cancelled`

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        client_id : typing.Optional[str]
            Reassign deposit to another client on the same rental operator account

        action : typing.Optional[DepositsUpdateRequestAction]
            Void the in-flight deposit payment and set status to `cancelled` (not the same as POST …/cancel which closes an active deposit)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsUpdateResponse
            Updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.deposits.update(
                id="id",
                client_id="cli_9f3k2a",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(
            id, client_id=client_id, action=action, request_options=request_options
        )
        return _response.data

    async def getcapture(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DepositsGetCaptureResponse:
        """
        Prefers the latest **paid** capture; if none, returns the most recent capture of any status. **404** when no capture exists yet.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsGetCaptureResponse
            Capture summary

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.deposits.getcapture(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getcapture(id, request_options=request_options)
        return _response.data

    async def capture(
        self,
        id: str,
        *,
        amount: int,
        idempotency_key: typing.Optional[str] = None,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DepositsCaptureResponse:
        """
        Charge the tenant card for the given amount in **cents** (min 1000). Requires a payment method on the deposit and capture-ready payout configuration on the linked rental operator's Gando account.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        amount : int
            Amount to capture in EUR cents (minimum 1000 = €10.00)

        idempotency_key : typing.Optional[str]
            Optional UUID v4 for request deduplication (24h). Same key + same body replays the cached response; same key + different body returns 409 `idempotency_key_conflict`.

        reason : typing.Optional[str]
            Optional reason shown in capture records and reporting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsCaptureResponse
            Capture processed (check `status` for outcome)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.deposits.capture(
                id="id",
                amount=50000,
                reason="Vehicle damage — bumper scratch",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.capture(
            id, amount=amount, idempotency_key=idempotency_key, reason=reason, request_options=request_options
        )
        return _response.data

    async def sendemails(
        self, id: str, *, emails: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> DepositsSendEmailsResponse:
        """
        Sends the deposit completion link to each address. Per-recipient success is returned in `results`; failed sends do not fail the whole request.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        emails : typing.Sequence[str]
            Recipient email addresses for the deposit completion link

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsSendEmailsResponse
            Attempted sends

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.deposits.sendemails(
                id="id",
                emails=["tenant@example.com", "tenant.spouse@example.com"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sendemails(id, emails=emails, request_options=request_options)
        return _response.data

    async def senddepositmail(
        self, id: str, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DepositsSendDepositMailResponse:
        """
        Single-recipient variant of `/email`. Returns provider `messageId` when available.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        email : str
            Single recipient for the deposit completion link

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsSendDepositMailResponse
            Send result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.deposits.senddepositmail(
                id="id",
                email="tenant@example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.senddepositmail(id, email=email, request_options=request_options)
        return _response.data

    async def cancel(
        self,
        id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DepositsCancelResponse:
        """
        Sets the deposit status to `close` (end-of-contract closure) and may send the closed-caution email. **Different from** `PATCH …` with `action: cancel` which voids the in-flight deposit payment and sets status to `cancelled`.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        idempotency_key : typing.Optional[str]
            Optional UUID v4 for request deduplication (24h). Same key + same body replays the cached response; same key + different body returns 409 `idempotency_key_conflict`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsCancelResponse
            Closed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.deposits.cancel(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel(id, idempotency_key=idempotency_key, request_options=request_options)
        return _response.data

    async def getpaymentmethod(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DepositsGetPaymentMethodResponse:
        """
        Requires payment processing to be configured and a saved payment method on the deposit.

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DepositsGetPaymentMethodResponse
            Masked PAN / brand

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.deposits.getpaymentmethod(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getpaymentmethod(id, request_options=request_options)
        return _response.data

    async def getpdf(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Returns raw **application/pdf** bytes (not JSON).

        Parameters
        ----------
        id : str
            Deposit (caution) unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            PDF document

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.deposits.getpdf(
                id="id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.getpdf(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
