

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.invoice import Invoice
from .raw_client import AsyncRawInvoicesClient, RawInvoicesClient
from .types.get_invoices_request_status import GetInvoicesRequestStatus


class InvoicesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInvoicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInvoicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInvoicesClient
        """
        return self._raw_client

    def get_invoices(
        self,
        *,
        status: typing.Optional[GetInvoicesRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Invoice]:
        """
        List invoices for your account. Only invoices from the past 3 years are returned.

        Parameters
        ----------
        status : typing.Optional[GetInvoicesRequestStatus]
            Only return invoices with this status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Invoice]
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.invoices.get_invoices()
        """
        _response = self._raw_client.get_invoices(status=status, request_options=request_options)
        return _response.data

    def find_invoice_by_number(
        self, invoice_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Invoice:
        """
        Parameters
        ----------
        invoice_id : int
            An invoice number

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Invoice
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.invoices.find_invoice_by_number(
            invoice_id=1,
        )
        """
        _response = self._raw_client.find_invoice_by_number(invoice_id, request_options=request_options)
        return _response.data


class AsyncInvoicesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInvoicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInvoicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInvoicesClient
        """
        return self._raw_client

    async def get_invoices(
        self,
        *,
        status: typing.Optional[GetInvoicesRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Invoice]:
        """
        List invoices for your account. Only invoices from the past 3 years are returned.

        Parameters
        ----------
        status : typing.Optional[GetInvoicesRequestStatus]
            Only return invoices with this status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Invoice]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.invoices.get_invoices()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_invoices(status=status, request_options=request_options)
        return _response.data

    async def find_invoice_by_number(
        self, invoice_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Invoice:
        """
        Parameters
        ----------
        invoice_id : int
            An invoice number

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Invoice
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.invoices.find_invoice_by_number(
                invoice_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_invoice_by_number(invoice_id, request_options=request_options)
        return _response.data
