

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.id_attribute import IdAttribute
from ..types.pagination_filter import PaginationFilter
from ..types.participant_transfers_response import ParticipantTransfersResponse
from ..types.participants_transfers_filter import ParticipantsTransfersFilter
from ..types.participants_transfers_response import ParticipantsTransfersResponse
from ..types.sorting_timestamps import SortingTimestamps
from .raw_client import AsyncRawTransfersClient, RawTransfersClient


class TransfersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTransfersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTransfersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTransfersClient
        """
        return self._raw_client

    def get_transfers(
        self,
        *,
        filter: typing.Optional[ParticipantsTransfersFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        sort: typing.Optional[SortingTimestamps] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParticipantsTransfersResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[ParticipantsTransfersFilter]

        page : typing.Optional[PaginationFilter]

        sort : typing.Optional[SortingTimestamps]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantsTransfersResponse
            A list of participants with transfers

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.transfers.get_transfers()
        """
        _response = self._raw_client.get_transfers(filter=filter, page=page, sort=sort, request_options=request_options)
        return _response.data

    def get_transfer(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ParticipantTransfersResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantTransfersResponse
            Transfers for a given participant

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.transfers.get_transfer(
            id="d0b4a32e-a272-489e-b30a-cb17131457fc",
        )
        """
        _response = self._raw_client.get_transfer(id, request_options=request_options)
        return _response.data


class AsyncTransfersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTransfersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTransfersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTransfersClient
        """
        return self._raw_client

    async def get_transfers(
        self,
        *,
        filter: typing.Optional[ParticipantsTransfersFilter] = None,
        page: typing.Optional[PaginationFilter] = None,
        sort: typing.Optional[SortingTimestamps] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParticipantsTransfersResponse:
        """
        Parameters
        ----------
        filter : typing.Optional[ParticipantsTransfersFilter]

        page : typing.Optional[PaginationFilter]

        sort : typing.Optional[SortingTimestamps]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantsTransfersResponse
            A list of participants with transfers

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.transfers.get_transfers()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_transfers(
            filter=filter, page=page, sort=sort, request_options=request_options
        )
        return _response.data

    async def get_transfer(
        self, id: IdAttribute, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ParticipantTransfersResponse:
        """
        Parameters
        ----------
        id : IdAttribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParticipantTransfersResponse
            Transfers for a given participant

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.transfers.get_transfer(
                id="d0b4a32e-a272-489e-b30a-cb17131457fc",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_transfer(id, request_options=request_options)
        return _response.data
