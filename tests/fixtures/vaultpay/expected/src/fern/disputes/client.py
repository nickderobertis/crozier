

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.dispute import Dispute
from .raw_client import AsyncRawDisputesClient, RawDisputesClient


OMIT = typing.cast(typing.Any, ...)


class DisputesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDisputesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDisputesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDisputesClient
        """
        return self._raw_client

    def get_dispute(self, dispute_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Dispute:
        """
        Retrieves details of a chargeback or inquiry dispute.

        Parameters
        ----------
        dispute_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dispute
            Dispute details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.disputes.get_dispute(
            dispute_id="dispute_id",
        )
        """
        _response = self._raw_client.get_dispute(dispute_id, request_options=request_options)
        return _response.data

    def submit_dispute_evidence(
        self,
        dispute_id: str,
        *,
        customer_communication: typing.Optional[str] = OMIT,
        receipt: typing.Optional[str] = OMIT,
        service_documentation: typing.Optional[str] = OMIT,
        shipping_tracking: typing.Optional[str] = OMIT,
        uncategorized_text: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Dispute:
        """
        Submit evidence to contest a dispute. Evidence must be submitted before
        the `evidence_due_by` deadline. Once submitted, evidence cannot be modified.

        Parameters
        ----------
        dispute_id : str

        customer_communication : typing.Optional[str]
            Relevant emails or chat logs with the customer

        receipt : typing.Optional[str]
            URL to the receipt or proof of delivery

        service_documentation : typing.Optional[str]
            Documentation proving the service was provided

        shipping_tracking : typing.Optional[str]
            Shipping carrier and tracking number

        uncategorized_text : typing.Optional[str]
            Any additional context

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dispute
            Evidence submitted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.disputes.submit_dispute_evidence(
            dispute_id="dispute_id",
        )
        """
        _response = self._raw_client.submit_dispute_evidence(
            dispute_id,
            customer_communication=customer_communication,
            receipt=receipt,
            service_documentation=service_documentation,
            shipping_tracking=shipping_tracking,
            uncategorized_text=uncategorized_text,
            request_options=request_options,
        )
        return _response.data


class AsyncDisputesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDisputesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDisputesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDisputesClient
        """
        return self._raw_client

    async def get_dispute(self, dispute_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Dispute:
        """
        Retrieves details of a chargeback or inquiry dispute.

        Parameters
        ----------
        dispute_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dispute
            Dispute details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes.get_dispute(
                dispute_id="dispute_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dispute(dispute_id, request_options=request_options)
        return _response.data

    async def submit_dispute_evidence(
        self,
        dispute_id: str,
        *,
        customer_communication: typing.Optional[str] = OMIT,
        receipt: typing.Optional[str] = OMIT,
        service_documentation: typing.Optional[str] = OMIT,
        shipping_tracking: typing.Optional[str] = OMIT,
        uncategorized_text: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Dispute:
        """
        Submit evidence to contest a dispute. Evidence must be submitted before
        the `evidence_due_by` deadline. Once submitted, evidence cannot be modified.

        Parameters
        ----------
        dispute_id : str

        customer_communication : typing.Optional[str]
            Relevant emails or chat logs with the customer

        receipt : typing.Optional[str]
            URL to the receipt or proof of delivery

        service_documentation : typing.Optional[str]
            Documentation proving the service was provided

        shipping_tracking : typing.Optional[str]
            Shipping carrier and tracking number

        uncategorized_text : typing.Optional[str]
            Any additional context

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Dispute
            Evidence submitted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.disputes.submit_dispute_evidence(
                dispute_id="dispute_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_dispute_evidence(
            dispute_id,
            customer_communication=customer_communication,
            receipt=receipt,
            service_documentation=service_documentation,
            shipping_tracking=shipping_tracking,
            uncategorized_text=uncategorized_text,
            request_options=request_options,
        )
        return _response.data
