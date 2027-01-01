

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawCounterpartClient, RawCounterpartClient


class CounterpartClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCounterpartClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCounterpartClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCounterpartClient
        """
        return self._raw_client

    def get_counterpart(
        self,
        municipality_id: str,
        *,
        party_id: str,
        stakeholder_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        party_id : str
            Party id

        stakeholder_type : typing.Optional[str]
            Stakeholder type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.counterpart.get_counterpart(
            municipality_id="municipalityId",
            party_id="partyId",
        )
        """
        _response = self._raw_client.get_counterpart(
            municipality_id, party_id=party_id, stakeholder_type=stakeholder_type, request_options=request_options
        )
        return _response.data


class AsyncCounterpartClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCounterpartClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCounterpartClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCounterpartClient
        """
        return self._raw_client

    async def get_counterpart(
        self,
        municipality_id: str,
        *,
        party_id: str,
        stakeholder_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        party_id : str
            Party id

        stakeholder_type : typing.Optional[str]
            Stakeholder type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.counterpart.get_counterpart(
                municipality_id="municipalityId",
                party_id="partyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_counterpart(
            municipality_id, party_id=party_id, stakeholder_type=stakeholder_type, request_options=request_options
        )
        return _response.data
