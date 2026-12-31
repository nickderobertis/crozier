

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.errand_event_count import ErrandEventCount
from ..types.errand_event_entry import ErrandEventEntry
from .raw_client import AsyncRawEventLogClient, RawEventLogClient


class EventLogClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEventLogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEventLogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEventLogClient
        """
        return self._raw_client

    def list5(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        action: typing.Optional[str] = None,
        actor: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        include_reads: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ErrandEventEntry]:
        """
        Optionally filter by action (READ/CREATE/UPDATE/DELETE), actor (the X-Sent-By value, e.g. an AD account) and source (HTTP access log or EVENT change log). Set includeReads=false for a clean 'what changed' timeline without the read noise.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        action : typing.Optional[str]

        actor : typing.Optional[str]

        source : typing.Optional[str]

        include_reads : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ErrandEventEntry]
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.event_log.list5(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.list5(
            municipality_id,
            namespace,
            errand_id,
            action=action,
            actor=actor,
            source=source,
            include_reads=include_reads,
            request_options=request_options,
        )
        return _response.data

    def count1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        action: typing.Optional[str] = None,
        actor: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        include_reads: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ErrandEventCount:
        """
        Honours the same filters as the list. With the defaults this is the total event count; set includeReads=false for the 'what changed' count without the read noise. Not recorded in the event log.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        action : typing.Optional[str]

        actor : typing.Optional[str]

        source : typing.Optional[str]

        include_reads : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ErrandEventCount
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.event_log.count1(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.count1(
            municipality_id,
            namespace,
            errand_id,
            action=action,
            actor=actor,
            source=source,
            include_reads=include_reads,
            request_options=request_options,
        )
        return _response.data


class AsyncEventLogClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEventLogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEventLogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEventLogClient
        """
        return self._raw_client

    async def list5(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        action: typing.Optional[str] = None,
        actor: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        include_reads: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ErrandEventEntry]:
        """
        Optionally filter by action (READ/CREATE/UPDATE/DELETE), actor (the X-Sent-By value, e.g. an AD account) and source (HTTP access log or EVENT change log). Set includeReads=false for a clean 'what changed' timeline without the read noise.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        action : typing.Optional[str]

        actor : typing.Optional[str]

        source : typing.Optional[str]

        include_reads : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ErrandEventEntry]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.event_log.list5(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list5(
            municipality_id,
            namespace,
            errand_id,
            action=action,
            actor=actor,
            source=source,
            include_reads=include_reads,
            request_options=request_options,
        )
        return _response.data

    async def count1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        action: typing.Optional[str] = None,
        actor: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        include_reads: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ErrandEventCount:
        """
        Honours the same filters as the list. With the defaults this is the total event count; set includeReads=false for the 'what changed' count without the read noise. Not recorded in the event log.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        action : typing.Optional[str]

        actor : typing.Optional[str]

        source : typing.Optional[str]

        include_reads : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ErrandEventCount
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.event_log.count1(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count1(
            municipality_id,
            namespace,
            errand_id,
            action=action,
            actor=actor,
            source=source,
            include_reads=include_reads,
            request_options=request_options,
        )
        return _response.data
