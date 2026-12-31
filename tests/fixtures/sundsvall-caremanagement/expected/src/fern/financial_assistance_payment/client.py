

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.payment_status_response import PaymentStatusResponse
from .raw_client import AsyncRawFinancialAssistancePaymentClient, RawFinancialAssistancePaymentClient


OMIT = typing.cast(typing.Any, ...)


class FinancialAssistancePaymentClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFinancialAssistancePaymentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFinancialAssistancePaymentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFinancialAssistancePaymentClient
        """
        return self._raw_client

    def check_payment_status(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaymentStatusResponse:
        """
        Reads whether the manual Lifecare payment for the applicant and application month has been registered, returning the effectuated flag and (when effectuated) the payment date. caremanagement makes no payment — payment is a manual caseworker step in Lifecare; the process polls this to detect when it is done.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM) the payment concerns

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaymentStatusResponse
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.financial_assistance_payment.check_payment_status(
            municipality_id="municipalityId",
            namespace="namespace",
            applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
            application_month="2026-06",
        )
        """
        _response = self._raw_client.check_payment_status(
            municipality_id,
            namespace,
            applicant=applicant,
            application_month=application_month,
            request_options=request_options,
        )
        return _response.data


class AsyncFinancialAssistancePaymentClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFinancialAssistancePaymentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFinancialAssistancePaymentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFinancialAssistancePaymentClient
        """
        return self._raw_client

    async def check_payment_status(
        self,
        municipality_id: str,
        namespace: str,
        *,
        applicant: str,
        application_month: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaymentStatusResponse:
        """
        Reads whether the manual Lifecare payment for the applicant and application month has been registered, returning the effectuated flag and (when effectuated) the payment date. caremanagement makes no payment — payment is a manual caseworker step in Lifecare; the process polls this to detect when it is done.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        applicant : str
            The applicant's partyId (personId GUID)

        application_month : str
            The application month (ISO year-month, yyyy-MM) the payment concerns

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaymentStatusResponse
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.financial_assistance_payment.check_payment_status(
                municipality_id="municipalityId",
                namespace="namespace",
                applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
                application_month="2026-06",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_payment_status(
            municipality_id,
            namespace,
            applicant=applicant,
            application_month=application_month,
            request_options=request_options,
        )
        return _response.data
