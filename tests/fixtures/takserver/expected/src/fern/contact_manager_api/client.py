

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_list_client_endpoint import ApiResponseListClientEndpoint
from .raw_client import AsyncRawContactManagerApiClient, RawContactManagerApiClient


class ContactManagerApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawContactManagerApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawContactManagerApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawContactManagerApiClient
        """
        return self._raw_client

    def get_client_endpoints(
        self,
        *,
        sec_ago: typing.Optional[int] = None,
        show_currently_connected_clients: typing.Optional[str] = None,
        show_most_recent_only: typing.Optional[str] = None,
        group: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseListClientEndpoint:
        """
        Parameters
        ----------
        sec_ago : typing.Optional[int]

        show_currently_connected_clients : typing.Optional[str]

        show_most_recent_only : typing.Optional[str]

        group : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListClientEndpoint
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.contact_manager_api.get_client_endpoints()
        """
        _response = self._raw_client.get_client_endpoints(
            sec_ago=sec_ago,
            show_currently_connected_clients=show_currently_connected_clients,
            show_most_recent_only=show_most_recent_only,
            group=group,
            request_options=request_options,
        )
        return _response.data


class AsyncContactManagerApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawContactManagerApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawContactManagerApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawContactManagerApiClient
        """
        return self._raw_client

    async def get_client_endpoints(
        self,
        *,
        sec_ago: typing.Optional[int] = None,
        show_currently_connected_clients: typing.Optional[str] = None,
        show_most_recent_only: typing.Optional[str] = None,
        group: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseListClientEndpoint:
        """
        Parameters
        ----------
        sec_ago : typing.Optional[int]

        show_currently_connected_clients : typing.Optional[str]

        show_most_recent_only : typing.Optional[str]

        group : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListClientEndpoint
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.contact_manager_api.get_client_endpoints()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_client_endpoints(
            sec_ago=sec_ago,
            show_currently_connected_clients=show_currently_connected_clients,
            show_most_recent_only=show_most_recent_only,
            group=group,
            request_options=request_options,
        )
        return _response.data
