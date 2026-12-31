

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.webhook_subscription_list import WebhookSubscriptionList
from .raw_client import AsyncRawWebhooksClient, RawWebhooksClient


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

    def get_available_web_hook_subscriptions_for_a_given_application(
        self,
        *,
        organization_id: str,
        application_id: typing.Optional[str] = None,
        api_id: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhookSubscriptionList:
        """
        This operation will provide a list of web hook topic subscriptions for a given application. If the api id is provided
        results will be filtered by the api Id.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        application_id : typing.Optional[str]
            **Application Identifier** consisting of the UUID of the Application.

        api_id : typing.Optional[str]
            **API ID** consisting of the **UUID** of the API.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookSubscriptionList
            OK.
            Topic list returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.webhooks.get_available_web_hook_subscriptions_for_a_given_application(
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_available_web_hook_subscriptions_for_a_given_application(
            organization_id=organization_id,
            application_id=application_id,
            api_id=api_id,
            wso2tenant=wso2tenant,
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

    async def get_available_web_hook_subscriptions_for_a_given_application(
        self,
        *,
        organization_id: str,
        application_id: typing.Optional[str] = None,
        api_id: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhookSubscriptionList:
        """
        This operation will provide a list of web hook topic subscriptions for a given application. If the api id is provided
        results will be filtered by the api Id.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        application_id : typing.Optional[str]
            **Application Identifier** consisting of the UUID of the Application.

        api_id : typing.Optional[str]
            **API ID** consisting of the **UUID** of the API.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookSubscriptionList
            OK.
            Topic list returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webhooks.get_available_web_hook_subscriptions_for_a_given_application(
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_available_web_hook_subscriptions_for_a_given_application(
            organization_id=organization_id,
            application_id=application_id,
            api_id=api_id,
            wso2tenant=wso2tenant,
            request_options=request_options,
        )
        return _response.data
