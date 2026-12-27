

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.timeline_continuity import TimelineContinuity
from .raw_client import AsyncRawTimelineClient, RawTimelineClient


class TimelineClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTimelineClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTimelineClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTimelineClient
        """
        return self._raw_client

    def get_api_v1timeline(
        self, *, multiverse: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TimelineContinuity]:
        """
        Get chronological timeline of movies and TV shows across different universes

        Parameters
        ----------
        multiverse : typing.Optional[str]
            Filter by specific multiverse designation (e.g., Earth-616, Earth-838)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TimelineContinuity]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.timeline.get_api_v1timeline(
            multiverse="Earth-616",
        )
        """
        _response = self._raw_client.get_api_v1timeline(multiverse=multiverse, request_options=request_options)
        return _response.data


class AsyncTimelineClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTimelineClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTimelineClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTimelineClient
        """
        return self._raw_client

    async def get_api_v1timeline(
        self, *, multiverse: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TimelineContinuity]:
        """
        Get chronological timeline of movies and TV shows across different universes

        Parameters
        ----------
        multiverse : typing.Optional[str]
            Filter by specific multiverse designation (e.g., Earth-616, Earth-838)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TimelineContinuity]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.timeline.get_api_v1timeline(
                multiverse="Earth-616",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1timeline(multiverse=multiverse, request_options=request_options)
        return _response.data
