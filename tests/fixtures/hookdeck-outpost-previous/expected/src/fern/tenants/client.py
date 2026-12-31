

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.portal_redirect import PortalRedirect
from ..types.success_response import SuccessResponse
from ..types.tenant import Tenant
from ..types.tenant_paginated_result import TenantPaginatedResult
from ..types.tenant_token import TenantToken
from .raw_client import AsyncRawTenantsClient, RawTenantsClient
from .types.get_tenant_portal_url_request_theme import GetTenantPortalUrlRequestTheme
from .types.list_tenants_request_dir import ListTenantsRequestDir


OMIT = typing.cast(typing.Any, ...)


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

    def list_tenants(
        self,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        dir: typing.Optional[ListTenantsRequestDir] = None,
        next: typing.Optional[str] = None,
        prev: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TenantPaginatedResult:
        """
        List all tenants with cursor-based pagination.

        > When self-hosting this endpoint requires Redis with RediSearch module (e.g., `redis/redis-stack-server`).
        If RediSearch is not available, this endpoint returns `501 Not Implemented`.

        When authenticated with a Tenant JWT, returns only the authenticated tenant.

        Parameters
        ----------
        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter tenants by ID(s). Use bracket notation for multiple values (e.g., `id[0]=t1&id[1]=t2` or `id[]=t1&id[]=t2`).

        limit : typing.Optional[int]
            Number of tenants to return per page (1-100, default 20).

        dir : typing.Optional[ListTenantsRequestDir]
            Sort direction.

        next : typing.Optional[str]
            Cursor for the next page of results. Mutually exclusive with `prev`.

        prev : typing.Optional[str]
            Cursor for the previous page of results. Mutually exclusive with `next`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TenantPaginatedResult
            List of tenants.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tenants.list_tenants()
        """
        _response = self._raw_client.list_tenants(
            id=id, limit=limit, dir=dir, next=next, prev=prev, request_options=request_options
        )
        return _response.data

    def get_tenant(self, tenant_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Tenant:
        """
        Retrieves details for a specific tenant.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tenant
            Tenant details.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tenants.get_tenant(
            tenant_id="tenant_id",
        )
        """
        _response = self._raw_client.get_tenant(tenant_id, request_options=request_options)
        return _response.data

    def upsert_tenant(
        self,
        tenant_id: str,
        *,
        metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Tenant:
        """
        Idempotently creates or updates a tenant. Required before associating destinations.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        metadata : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional key/value metadata to store with the tenant.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tenant
            Tenant updated details.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tenants.upsert_tenant(
            tenant_id="tenant_id",
            metadata={"name": "Acme Inc."},
        )
        """
        _response = self._raw_client.upsert_tenant(tenant_id, metadata=metadata, request_options=request_options)
        return _response.data

    def delete_tenant(
        self, tenant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SuccessResponse:
        """
        Deletes the tenant and all associated destinations.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuccessResponse
            Success confirmation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tenants.delete_tenant(
            tenant_id="tenant_id",
        )
        """
        _response = self._raw_client.delete_tenant(tenant_id, request_options=request_options)
        return _response.data

    def get_tenant_portal_url(
        self,
        tenant_id: str,
        *,
        theme: typing.Optional[GetTenantPortalUrlRequestTheme] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortalRedirect:
        """
        Returns a redirect URL containing a JWT to authenticate the user with the portal. Requires Admin API Key.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        theme : typing.Optional[GetTenantPortalUrlRequestTheme]
            Optional theme preference for the portal.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortalRedirect
            Portal redirect URL.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tenants.get_tenant_portal_url(
            tenant_id="tenant_id",
        )
        """
        _response = self._raw_client.get_tenant_portal_url(tenant_id, theme=theme, request_options=request_options)
        return _response.data

    def get_tenant_token(
        self, tenant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TenantToken:
        """
        Returns a JWT token scoped to the tenant for safe browser API calls. Requires Admin API Key.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TenantToken
            Tenant JWT token.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tenants.get_tenant_token(
            tenant_id="tenant_id",
        )
        """
        _response = self._raw_client.get_tenant_token(tenant_id, request_options=request_options)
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

    async def list_tenants(
        self,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        dir: typing.Optional[ListTenantsRequestDir] = None,
        next: typing.Optional[str] = None,
        prev: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TenantPaginatedResult:
        """
        List all tenants with cursor-based pagination.

        > When self-hosting this endpoint requires Redis with RediSearch module (e.g., `redis/redis-stack-server`).
        If RediSearch is not available, this endpoint returns `501 Not Implemented`.

        When authenticated with a Tenant JWT, returns only the authenticated tenant.

        Parameters
        ----------
        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter tenants by ID(s). Use bracket notation for multiple values (e.g., `id[0]=t1&id[1]=t2` or `id[]=t1&id[]=t2`).

        limit : typing.Optional[int]
            Number of tenants to return per page (1-100, default 20).

        dir : typing.Optional[ListTenantsRequestDir]
            Sort direction.

        next : typing.Optional[str]
            Cursor for the next page of results. Mutually exclusive with `prev`.

        prev : typing.Optional[str]
            Cursor for the previous page of results. Mutually exclusive with `next`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TenantPaginatedResult
            List of tenants.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tenants.list_tenants()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tenants(
            id=id, limit=limit, dir=dir, next=next, prev=prev, request_options=request_options
        )
        return _response.data

    async def get_tenant(self, tenant_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Tenant:
        """
        Retrieves details for a specific tenant.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tenant
            Tenant details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tenants.get_tenant(
                tenant_id="tenant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tenant(tenant_id, request_options=request_options)
        return _response.data

    async def upsert_tenant(
        self,
        tenant_id: str,
        *,
        metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Tenant:
        """
        Idempotently creates or updates a tenant. Required before associating destinations.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        metadata : typing.Optional[typing.Dict[str, typing.Optional[str]]]
            Optional key/value metadata to store with the tenant.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tenant
            Tenant updated details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tenants.upsert_tenant(
                tenant_id="tenant_id",
                metadata={"name": "Acme Inc."},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upsert_tenant(tenant_id, metadata=metadata, request_options=request_options)
        return _response.data

    async def delete_tenant(
        self, tenant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SuccessResponse:
        """
        Deletes the tenant and all associated destinations.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuccessResponse
            Success confirmation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tenants.delete_tenant(
                tenant_id="tenant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_tenant(tenant_id, request_options=request_options)
        return _response.data

    async def get_tenant_portal_url(
        self,
        tenant_id: str,
        *,
        theme: typing.Optional[GetTenantPortalUrlRequestTheme] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortalRedirect:
        """
        Returns a redirect URL containing a JWT to authenticate the user with the portal. Requires Admin API Key.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        theme : typing.Optional[GetTenantPortalUrlRequestTheme]
            Optional theme preference for the portal.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortalRedirect
            Portal redirect URL.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tenants.get_tenant_portal_url(
                tenant_id="tenant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tenant_portal_url(
            tenant_id, theme=theme, request_options=request_options
        )
        return _response.data

    async def get_tenant_token(
        self, tenant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TenantToken:
        """
        Returns a JWT token scoped to the tenant for safe browser API calls. Requires Admin API Key.

        Parameters
        ----------
        tenant_id : str
            The ID of the tenant. Required when using AdminApiKey authentication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TenantToken
            Tenant JWT token.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tenants.get_tenant_token(
                tenant_id="tenant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tenant_token(tenant_id, request_options=request_options)
        return _response.data
