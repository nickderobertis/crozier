

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.tenant_list import TenantList
from .raw_client import AsyncRawTenantsClient, RawTenantsClient
from .types.get_tenants_request_state import GetTenantsRequestState


class TenantsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTenantsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTenantsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTenantsClient
        """
        return self._raw_client

    def get_tenants_by_state(
        self,
        *,
        organization_id: str,
        state: typing.Optional[GetTenantsRequestState] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TenantList:
        """
        This operation is used to get tenants by state

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        state : typing.Optional[GetTenantsRequestState]
            The state represents the current state of the tenant

            Supported states are [ active, inactive]

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TenantList
            OK.
            Tenant names returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tenants.get_tenants_by_state(
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_tenants_by_state(
            organization_id=organization_id, state=state, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data


class AsyncTenantsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTenantsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTenantsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTenantsClient
        """
        return self._raw_client

    async def get_tenants_by_state(
        self,
        *,
        organization_id: str,
        state: typing.Optional[GetTenantsRequestState] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TenantList:
        """
        This operation is used to get tenants by state

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        state : typing.Optional[GetTenantsRequestState]
            The state represents the current state of the tenant

            Supported states are [ active, inactive]

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TenantList
            OK.
            Tenant names returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tenants.get_tenants_by_state(
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tenants_by_state(
            organization_id=organization_id, state=state, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data
