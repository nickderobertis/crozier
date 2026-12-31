

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_monetization_usage import ApiMonetizationUsage
from .raw_client import AsyncRawApiMonetizationClient, RawApiMonetizationClient


class ApiMonetizationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApiMonetizationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApiMonetizationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApiMonetizationClient
        """
        return self._raw_client

    def get_details_of_a_pending_invoice_for_a_monetized_subscription_with_metered_billing(
        self, subscription_id: str, *, organization_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiMonetizationUsage:
        """
        This operation can be used to get details of a pending invoice for a monetized subscription with metered billing.

        Parameters
        ----------
        subscription_id : str
            Subscription Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiMonetizationUsage
            OK.
            Details of a pending invoice returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.api_monetization.get_details_of_a_pending_invoice_for_a_monetized_subscription_with_metered_billing(
            subscription_id="subscriptionId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_details_of_a_pending_invoice_for_a_monetized_subscription_with_metered_billing(
            subscription_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data


class AsyncApiMonetizationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApiMonetizationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApiMonetizationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApiMonetizationClient
        """
        return self._raw_client

    async def get_details_of_a_pending_invoice_for_a_monetized_subscription_with_metered_billing(
        self, subscription_id: str, *, organization_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiMonetizationUsage:
        """
        This operation can be used to get details of a pending invoice for a monetized subscription with metered billing.

        Parameters
        ----------
        subscription_id : str
            Subscription Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiMonetizationUsage
            OK.
            Details of a pending invoice returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_monetization.get_details_of_a_pending_invoice_for_a_monetized_subscription_with_metered_billing(
                subscription_id="subscriptionId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = (
            await self._raw_client.get_details_of_a_pending_invoice_for_a_monetized_subscription_with_metered_billing(
                subscription_id, organization_id=organization_id, request_options=request_options
            )
        )
        return _response.data
