

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.topic_list import TopicList
from .raw_client import AsyncRawTopicsClient, RawTopicsClient


class TopicsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTopicsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTopicsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTopicsClient
        """
        return self._raw_client

    def get_a_list_of_available_topics_for_a_given_async_api(
        self,
        api_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TopicList:
        """
        This operation will provide a list of topics available for a given Async API, based on the provided API ID.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopicList
            OK.
            Topic list returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.topics.get_a_list_of_available_topics_for_a_given_async_api(
            api_id="apiId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_a_list_of_available_topics_for_a_given_async_api(
            api_id, organization_id=organization_id, wso2tenant=wso2tenant, request_options=request_options
        )
        return _response.data


class AsyncTopicsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTopicsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTopicsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTopicsClient
        """
        return self._raw_client

    async def get_a_list_of_available_topics_for_a_given_async_api(
        self,
        api_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TopicList:
        """
        This operation will provide a list of topics available for a given Async API, based on the provided API ID.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopicList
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
            await client.topics.get_a_list_of_available_topics_for_a_given_async_api(
                api_id="apiId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_list_of_available_topics_for_a_given_async_api(
            api_id, organization_id=organization_id, wso2tenant=wso2tenant, request_options=request_options
        )
        return _response.data
