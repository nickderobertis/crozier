

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.graph_ql_query_complexity_info import GraphQlQueryComplexityInfo
from ..types.graph_ql_schema_type_list import GraphQlSchemaTypeList
from .raw_client import AsyncRawGraphQlPoliciesClient, RawGraphQlPoliciesClient


class GraphQlPoliciesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGraphQlPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGraphQlPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGraphQlPoliciesClient
        """
        return self._raw_client

    def get_the_complexity_related_details_of_an_api(
        self, api_id: str, *, organization_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GraphQlQueryComplexityInfo:
        """
        This operation can be used to retrieve complexity related details belonging to an API by providing the API id.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GraphQlQueryComplexityInfo
            OK.
            Requested complexity details returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.graph_ql_policies.get_the_complexity_related_details_of_an_api(
            api_id="apiId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_the_complexity_related_details_of_an_api(
            api_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def retrieve_types_and_fields_of_a_graph_ql_schema(
        self, api_id: str, *, organization_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GraphQlSchemaTypeList:
        """
        This operation can be used to retrieve all types and fields of the GraphQL Schema by providing the API id.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GraphQlSchemaTypeList
            OK.
            Types and fields returned successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.graph_ql_policies.retrieve_types_and_fields_of_a_graph_ql_schema(
            api_id="apiId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.retrieve_types_and_fields_of_a_graph_ql_schema(
            api_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data


class AsyncGraphQlPoliciesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGraphQlPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGraphQlPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGraphQlPoliciesClient
        """
        return self._raw_client

    async def get_the_complexity_related_details_of_an_api(
        self, api_id: str, *, organization_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GraphQlQueryComplexityInfo:
        """
        This operation can be used to retrieve complexity related details belonging to an API by providing the API id.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GraphQlQueryComplexityInfo
            OK.
            Requested complexity details returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.graph_ql_policies.get_the_complexity_related_details_of_an_api(
                api_id="apiId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_the_complexity_related_details_of_an_api(
            api_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def retrieve_types_and_fields_of_a_graph_ql_schema(
        self, api_id: str, *, organization_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GraphQlSchemaTypeList:
        """
        This operation can be used to retrieve all types and fields of the GraphQL Schema by providing the API id.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GraphQlSchemaTypeList
            OK.
            Types and fields returned successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.graph_ql_policies.retrieve_types_and_fields_of_a_graph_ql_schema(
                api_id="apiId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_types_and_fields_of_a_graph_ql_schema(
            api_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data
