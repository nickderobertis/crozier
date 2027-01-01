

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.organization_policy import OrganizationPolicy
from .raw_client import AsyncRawOrganizationPolicyControllerClient, RawOrganizationPolicyControllerClient


class OrganizationPolicyControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOrganizationPolicyControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOrganizationPolicyControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOrganizationPolicyControllerClient
        """
        return self._raw_client

    def organizations_get_organization_policy(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationPolicy:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationPolicy
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_policy_controller.organizations_get_organization_policy(
            id="id",
        )
        """
        _response = self._raw_client.organizations_get_organization_policy(id, request_options=request_options)
        return _response.data

    def organizations_remove_policy(
        self, policy_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        policy_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_policy_controller.organizations_remove_policy(
            policy_id="policyId",
        )
        """
        _response = self._raw_client.organizations_remove_policy(policy_id, request_options=request_options)
        return _response.data


class AsyncOrganizationPolicyControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOrganizationPolicyControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOrganizationPolicyControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOrganizationPolicyControllerClient
        """
        return self._raw_client

    async def organizations_get_organization_policy(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationPolicy:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationPolicy
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_policy_controller.organizations_get_organization_policy(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_get_organization_policy(id, request_options=request_options)
        return _response.data

    async def organizations_remove_policy(
        self, policy_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        policy_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_policy_controller.organizations_remove_policy(
                policy_id="policyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_remove_policy(policy_id, request_options=request_options)
        return _response.data
