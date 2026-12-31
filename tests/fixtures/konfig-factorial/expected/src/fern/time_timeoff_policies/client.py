

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.policy import Policy
from .raw_client import AsyncRawTimeTimeoffPoliciesClient, RawTimeTimeoffPoliciesClient


class TimeTimeoffPoliciesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTimeTimeoffPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTimeTimeoffPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTimeTimeoffPoliciesClient
        """
        return self._raw_client

    def get_time_off_policies(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Policy]:
        """
        This endpoint allows you to retrieve time off policies for a company

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Policy]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_timeoff_policies.get_time_off_policies()
        """
        _response = self._raw_client.get_time_off_policies(request_options=request_options)
        return _response.data

    def get_a_time_off_policy(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Policy:
        """
        This endpoint allows you to retrieve a time off policy for a company

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Policy
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_timeoff_policies.get_a_time_off_policy(
            id=1,
        )
        """
        _response = self._raw_client.get_a_time_off_policy(id, request_options=request_options)
        return _response.data


class AsyncTimeTimeoffPoliciesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTimeTimeoffPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTimeTimeoffPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTimeTimeoffPoliciesClient
        """
        return self._raw_client

    async def get_time_off_policies(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Policy]:
        """
        This endpoint allows you to retrieve time off policies for a company

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Policy]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.time_timeoff_policies.get_time_off_policies()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_time_off_policies(request_options=request_options)
        return _response.data

    async def get_a_time_off_policy(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Policy:
        """
        This endpoint allows you to retrieve a time off policy for a company

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Policy
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.time_timeoff_policies.get_a_time_off_policy(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_time_off_policy(id, request_options=request_options)
        return _response.data
