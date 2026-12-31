

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.refund import Refund
from .raw_client import AsyncRawRefundsClient, RawRefundsClient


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

    def get(self, refund_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Refund:
        """
        Shows details for a refund, by ID.

        Parameters
        ----------
        refund_id : str
            The PayPal-generated ID for the refund for which to show details.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Refund
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that shows refund details.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.refunds.get(
            refund_id="refund_id",
        )
        """
        _response = self._raw_client.get(refund_id, request_options=request_options)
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

    async def get(self, refund_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Refund:
        """
        Shows details for a refund, by ID.

        Parameters
        ----------
        refund_id : str
            The PayPal-generated ID for the refund for which to show details.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Refund
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that shows refund details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.refunds.get(
                refund_id="refund_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(refund_id, request_options=request_options)
        return _response.data
