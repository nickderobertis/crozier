

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.statistics_response import StatisticsResponse
from .raw_client import AsyncRawStatisticsClient, RawStatisticsClient


class StatisticsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStatisticsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStatisticsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStatisticsClient
        """
        return self._raw_client

    def get_statistics(
        self,
        municipality_id: str,
        namespace: str,
        *,
        type_slug: typing.Optional[str] = None,
        from_: typing.Optional[dt.datetime] = None,
        to: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatisticsResponse:
        """
        Aggregates the number of errands per status and per assigned user, optionally filtered by errand type and creation date.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        type_slug : typing.Optional[str]
            Filter on errand type (module). Omit for statistics across all types.

        from_ : typing.Optional[dt.datetime]
            Count only errands created at or after this point in time (ISO-8601).

        to : typing.Optional[dt.datetime]
            Count only errands created at or before this point in time (ISO-8601).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatisticsResponse
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.statistics.get_statistics(
            municipality_id="municipalityId",
            namespace="namespace",
        )
        """
        _response = self._raw_client.get_statistics(
            municipality_id, namespace, type_slug=type_slug, from_=from_, to=to, request_options=request_options
        )
        return _response.data


class AsyncStatisticsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStatisticsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStatisticsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStatisticsClient
        """
        return self._raw_client

    async def get_statistics(
        self,
        municipality_id: str,
        namespace: str,
        *,
        type_slug: typing.Optional[str] = None,
        from_: typing.Optional[dt.datetime] = None,
        to: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatisticsResponse:
        """
        Aggregates the number of errands per status and per assigned user, optionally filtered by errand type and creation date.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        type_slug : typing.Optional[str]
            Filter on errand type (module). Omit for statistics across all types.

        from_ : typing.Optional[dt.datetime]
            Count only errands created at or after this point in time (ISO-8601).

        to : typing.Optional[dt.datetime]
            Count only errands created at or before this point in time (ISO-8601).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatisticsResponse
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.statistics.get_statistics(
                municipality_id="municipalityId",
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_statistics(
            municipality_id, namespace, type_slug=type_slug, from_=from_, to=to, request_options=request_options
        )
        return _response.data
