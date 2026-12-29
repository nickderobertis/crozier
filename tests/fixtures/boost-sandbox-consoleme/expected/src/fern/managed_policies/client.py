

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.web_response import WebResponse
from .raw_client import AsyncRawManagedPoliciesClient, RawManagedPoliciesClient


class ManagedPoliciesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManagedPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManagedPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManagedPoliciesClient
        """
        return self._raw_client

    def get_details_about_managed_policies_attached_to_a_role(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebResponse:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.managed_policies.get_details_about_managed_policies_attached_to_a_role(
            account_id="account_id",
            role_name="fake_account_admin",
        )
        """
        _response = self._raw_client.get_details_about_managed_policies_attached_to_a_role(
            account_id, role_name, request_options=request_options
        )
        return _response.data


class AsyncManagedPoliciesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManagedPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManagedPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManagedPoliciesClient
        """
        return self._raw_client

    async def get_details_about_managed_policies_attached_to_a_role(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebResponse:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.managed_policies.get_details_about_managed_policies_attached_to_a_role(
                account_id="account_id",
                role_name="fake_account_admin",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_details_about_managed_policies_attached_to_a_role(
            account_id, role_name, request_options=request_options
        )
        return _response.data
