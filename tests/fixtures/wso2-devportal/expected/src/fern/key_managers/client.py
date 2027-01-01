

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.key_manager_list import KeyManagerList
from .raw_client import AsyncRawKeyManagersClient, RawKeyManagersClient


class KeyManagersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawKeyManagersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawKeyManagersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawKeyManagersClient
        """
        return self._raw_client

    def get_all_key_managers(
        self,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KeyManagerList:
        """
        Get all Key managers

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeyManagerList
            OK.
            Key Manager list returned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.key_managers.get_all_key_managers(
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_all_key_managers(
            organization_id=organization_id, wso2tenant=wso2tenant, request_options=request_options
        )
        return _response.data


class AsyncKeyManagersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawKeyManagersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawKeyManagersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawKeyManagersClient
        """
        return self._raw_client

    async def get_all_key_managers(
        self,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> KeyManagerList:
        """
        Get all Key managers

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        KeyManagerList
            OK.
            Key Manager list returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.key_managers.get_all_key_managers(
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_key_managers(
            organization_id=organization_id, wso2tenant=wso2tenant, request_options=request_options
        )
        return _response.data
