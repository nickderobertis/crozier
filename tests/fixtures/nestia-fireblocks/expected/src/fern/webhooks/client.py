

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.resend_webhooks_response import ResendWebhooksResponse
from .raw_client import AsyncRawWebhooksClient, RawWebhooksClient


OMIT = typing.cast(typing.Any, ...)


class WebhooksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWebhooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWebhooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWebhooksClient
        """
        return self._raw_client

    def resend_failed_webhooks(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResendWebhooksResponse:
        """
        Resends all failed webhook notifications.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResendWebhooksResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.webhooks.resend_failed_webhooks()
        """
        _response = self._raw_client.resend_failed_webhooks(request_options=request_options)
        return _response.data

    def resend_failed_webhooks_for_a_transaction_by_id(
        self,
        tx_id: str,
        *,
        resend_created: typing.Optional[bool] = OMIT,
        resend_status_updated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Resends failed webhook notifications for a transaction by ID.

        Parameters
        ----------
        tx_id : str
            The ID of the transaction for webhooks

        resend_created : typing.Optional[bool]

        resend_status_updated : typing.Optional[bool]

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
        client.webhooks.resend_failed_webhooks_for_a_transaction_by_id(
            tx_id="txId",
        )
        """
        _response = self._raw_client.resend_failed_webhooks_for_a_transaction_by_id(
            tx_id,
            resend_created=resend_created,
            resend_status_updated=resend_status_updated,
            request_options=request_options,
        )
        return _response.data


class AsyncWebhooksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWebhooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWebhooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWebhooksClient
        """
        return self._raw_client

    async def resend_failed_webhooks(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResendWebhooksResponse:
        """
        Resends all failed webhook notifications.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResendWebhooksResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webhooks.resend_failed_webhooks()


        asyncio.run(main())
        """
        _response = await self._raw_client.resend_failed_webhooks(request_options=request_options)
        return _response.data

    async def resend_failed_webhooks_for_a_transaction_by_id(
        self,
        tx_id: str,
        *,
        resend_created: typing.Optional[bool] = OMIT,
        resend_status_updated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Resends failed webhook notifications for a transaction by ID.

        Parameters
        ----------
        tx_id : str
            The ID of the transaction for webhooks

        resend_created : typing.Optional[bool]

        resend_status_updated : typing.Optional[bool]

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
            await client.webhooks.resend_failed_webhooks_for_a_transaction_by_id(
                tx_id="txId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resend_failed_webhooks_for_a_transaction_by_id(
            tx_id,
            resend_created=resend_created,
            resend_status_updated=resend_status_updated,
            request_options=request_options,
        )
        return _response.data
