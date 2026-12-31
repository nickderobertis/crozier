

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.search_result_list import SearchResultList
from .raw_client import AsyncRawUnifiedSearchClient, RawUnifiedSearchClient


class UnifiedSearchClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUnifiedSearchClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUnifiedSearchClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUnifiedSearchClient
        """
        return self._raw_client

    def retrieve_search_ap_is_and_api_documents_by_content(
        self,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        query: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SearchResultList:
        """
        This operation provides you a list of available APIs and API Documents qualifying the given keyword match.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        query : typing.Optional[str]
            **Search**.

            You can search by using providing the search term in the query parameters.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchResultList
            OK.
            List of qualifying APIs and docs is returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.unified_search.retrieve_search_ap_is_and_api_documents_by_content(
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.retrieve_search_ap_is_and_api_documents_by_content(
            organization_id=organization_id,
            limit=limit,
            offset=offset,
            query=query,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data


class AsyncUnifiedSearchClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUnifiedSearchClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUnifiedSearchClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUnifiedSearchClient
        """
        return self._raw_client

    async def retrieve_search_ap_is_and_api_documents_by_content(
        self,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        query: typing.Optional[str] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SearchResultList:
        """
        This operation provides you a list of available APIs and API Documents qualifying the given keyword match.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        query : typing.Optional[str]
            **Search**.

            You can search by using providing the search term in the query parameters.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchResultList
            OK.
            List of qualifying APIs and docs is returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.unified_search.retrieve_search_ap_is_and_api_documents_by_content(
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_search_ap_is_and_api_documents_by_content(
            organization_id=organization_id,
            limit=limit,
            offset=offset,
            query=query,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data
