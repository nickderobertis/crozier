

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.remote_subscription import RemoteSubscription
from .raw_client import AsyncRawContactsApiClient, RawContactsApiClient
from .types.get_all_contacts_request_direction import GetAllContactsRequestDirection
from .types.get_all_contacts_request_sort_by import GetAllContactsRequestSortBy


class ContactsApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawContactsApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawContactsApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawContactsApiClient
        """
        return self._raw_client

    def get_all_contacts(
        self,
        *,
        sort_by: typing.Optional[GetAllContactsRequestSortBy] = None,
        direction: typing.Optional[GetAllContactsRequestDirection] = None,
        no_federates: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RemoteSubscription]:
        """
        Parameters
        ----------
        sort_by : typing.Optional[GetAllContactsRequestSortBy]

        direction : typing.Optional[GetAllContactsRequestDirection]

        no_federates : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RemoteSubscription]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.contacts_api.get_all_contacts()
        """
        _response = self._raw_client.get_all_contacts(
            sort_by=sort_by, direction=direction, no_federates=no_federates, request_options=request_options
        )
        return _response.data


class AsyncContactsApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawContactsApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawContactsApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawContactsApiClient
        """
        return self._raw_client

    async def get_all_contacts(
        self,
        *,
        sort_by: typing.Optional[GetAllContactsRequestSortBy] = None,
        direction: typing.Optional[GetAllContactsRequestDirection] = None,
        no_federates: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[RemoteSubscription]:
        """
        Parameters
        ----------
        sort_by : typing.Optional[GetAllContactsRequestSortBy]

        direction : typing.Optional[GetAllContactsRequestDirection]

        no_federates : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RemoteSubscription]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.contacts_api.get_all_contacts()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_contacts(
            sort_by=sort_by, direction=direction, no_federates=no_federates, request_options=request_options
        )
        return _response.data
