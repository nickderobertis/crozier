

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.web_response import WebResponse
from .raw_client import AsyncRawServiceControlPoliciesClient, RawServiceControlPoliciesClient


class ServiceControlPoliciesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawServiceControlPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawServiceControlPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawServiceControlPoliciesClient
        """
        return self._raw_client

    def get_details_about_service_control_policies_targeting_an_account_or_organizational_unit(
        self, account_or_ou_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebResponse:
        """
        Parameters
        ----------
        account_or_ou_id : str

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
        client.service_control_policies.get_details_about_service_control_policies_targeting_an_account_or_organizational_unit(
            account_or_ou_id="account_or_ou_id",
        )
        """
        _response = (
            self._raw_client.get_details_about_service_control_policies_targeting_an_account_or_organizational_unit(
                account_or_ou_id, request_options=request_options
            )
        )
        return _response.data


class AsyncServiceControlPoliciesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawServiceControlPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawServiceControlPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawServiceControlPoliciesClient
        """
        return self._raw_client

    async def get_details_about_service_control_policies_targeting_an_account_or_organizational_unit(
        self, account_or_ou_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebResponse:
        """
        Parameters
        ----------
        account_or_ou_id : str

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
            await client.service_control_policies.get_details_about_service_control_policies_targeting_an_account_or_organizational_unit(
                account_or_ou_id="account_or_ou_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_details_about_service_control_policies_targeting_an_account_or_organizational_unit(
            account_or_ou_id, request_options=request_options
        )
        return _response.data
