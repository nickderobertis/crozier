

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.public_webhook_key import PublicWebhookKey
from .raw_client import AsyncRawWebhookKeysClient, RawWebhookKeysClient


class WebhookKeysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWebhookKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWebhookKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWebhookKeysClient
        """
        return self._raw_client

    def get_public_webhook_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PublicWebhookKey]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PublicWebhookKey]
            The public webhook keys were returned successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.webhook_keys.get_public_webhook_keys()
        """
        _response = self._raw_client.get_public_webhook_keys(request_options=request_options)
        return _response.data


class AsyncWebhookKeysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWebhookKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWebhookKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWebhookKeysClient
        """
        return self._raw_client

    async def get_public_webhook_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PublicWebhookKey]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PublicWebhookKey]
            The public webhook keys were returned successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.webhook_keys.get_public_webhook_keys()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_public_webhook_keys(request_options=request_options)
        return _response.data
