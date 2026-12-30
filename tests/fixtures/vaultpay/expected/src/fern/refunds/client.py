

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.refund import Refund
from .raw_client import AsyncRawRefundsClient, RawRefundsClient
from .types.create_refund_request_reason import CreateRefundRequestReason


OMIT = typing.cast(typing.Any, ...)


class RefundsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRefundsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRefundsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRefundsClient
        """
        return self._raw_client

    def create_refund(
        self,
        *,
        charge_id: str,
        idempotency_key: typing.Optional[str] = None,
        amount: typing.Optional[int] = OMIT,
        reason: typing.Optional[CreateRefundRequestReason] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Refund:
        """
        Creates a full or partial refund for a previously succeeded charge.

        - **Card refunds**: Processed within 5-10 business days
        - **ACH refunds**: Processed within 3-5 business days
        - **RTP refunds**: Not supported (use a new outbound payment instead)
        - **Wire refunds**: Manual process, contact support

        Parameters
        ----------
        charge_id : str
            ID of the charge to refund

        idempotency_key : typing.Optional[str]
            Unique key to ensure idempotent requests. Use a UUID v4.
            Requests with the same key within 24 hours return the cached response.

        amount : typing.Optional[int]
            Amount to refund in smallest currency unit.
            If omitted, a full refund is issued.

        reason : typing.Optional[CreateRefundRequestReason]

        metadata : typing.Optional[typing.Dict[str, str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Refund
            Refund created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.refunds.create_refund(
            idempotency_key="550e8400-e29b-41d4-a716-446655440000",
            charge_id="charge_id",
        )
        """
        _response = self._raw_client.create_refund(
            charge_id=charge_id,
            idempotency_key=idempotency_key,
            amount=amount,
            reason=reason,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data


class AsyncRefundsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRefundsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRefundsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRefundsClient
        """
        return self._raw_client

    async def create_refund(
        self,
        *,
        charge_id: str,
        idempotency_key: typing.Optional[str] = None,
        amount: typing.Optional[int] = OMIT,
        reason: typing.Optional[CreateRefundRequestReason] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Refund:
        """
        Creates a full or partial refund for a previously succeeded charge.

        - **Card refunds**: Processed within 5-10 business days
        - **ACH refunds**: Processed within 3-5 business days
        - **RTP refunds**: Not supported (use a new outbound payment instead)
        - **Wire refunds**: Manual process, contact support

        Parameters
        ----------
        charge_id : str
            ID of the charge to refund

        idempotency_key : typing.Optional[str]
            Unique key to ensure idempotent requests. Use a UUID v4.
            Requests with the same key within 24 hours return the cached response.

        amount : typing.Optional[int]
            Amount to refund in smallest currency unit.
            If omitted, a full refund is issued.

        reason : typing.Optional[CreateRefundRequestReason]

        metadata : typing.Optional[typing.Dict[str, str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Refund
            Refund created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.refunds.create_refund(
                idempotency_key="550e8400-e29b-41d4-a716-446655440000",
                charge_id="charge_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_refund(
            charge_id=charge_id,
            idempotency_key=idempotency_key,
            amount=amount,
            reason=reason,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data
