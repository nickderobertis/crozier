

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawCotApiClient, RawCotApiClient


class CotApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCotApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCotApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCotApiClient
        """
        return self._raw_client

    def get_cot_events(
        self,
        *,
        uids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        uids : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cot_api.get_cot_events(
            uids=["uids"],
        )
        """
        _response = self._raw_client.get_cot_events(uids=uids, request_options=request_options)
        return _response.data

    def get_cot_event(self, uid: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cot_api.get_cot_event(
            uid="uid",
        )
        """
        _response = self._raw_client.get_cot_event(uid, request_options=request_options)
        return _response.data

    def get_all_cot_events(
        self,
        uid: str,
        *,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        uid : str

        secago : typing.Optional[int]

        start : typing.Optional[dt.datetime]

        end : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cot_api.get_all_cot_events(
            uid="uid",
        )
        """
        _response = self._raw_client.get_all_cot_events(
            uid, secago=secago, start=start, end=end, request_options=request_options
        )
        return _response.data

    def get_cot_events_by_time_and_bbox(
        self,
        *,
        start: dt.datetime,
        end: dt.datetime,
        left: typing.Optional[float] = None,
        bottom: typing.Optional[float] = None,
        right: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        start : dt.datetime

        end : dt.datetime

        left : typing.Optional[float]

        bottom : typing.Optional[float]

        right : typing.Optional[float]

        top : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi()
        client.cot_api.get_cot_events_by_time_and_bbox(
            start=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
            end=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.get_cot_events_by_time_and_bbox(
            start=start, end=end, left=left, bottom=bottom, right=right, top=top, request_options=request_options
        )
        return _response.data

    def get_cot_events_by_time_and_bbox1(
        self, *, search: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        search : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cot_api.get_cot_events_by_time_and_bbox1()
        """
        _response = self._raw_client.get_cot_events_by_time_and_bbox1(search=search, request_options=request_options)
        return _response.data


class AsyncCotApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCotApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCotApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCotApiClient
        """
        return self._raw_client

    async def get_cot_events(
        self,
        *,
        uids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        uids : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cot_api.get_cot_events(
                uids=["uids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cot_events(uids=uids, request_options=request_options)
        return _response.data

    async def get_cot_event(self, uid: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cot_api.get_cot_event(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cot_event(uid, request_options=request_options)
        return _response.data

    async def get_all_cot_events(
        self,
        uid: str,
        *,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        uid : str

        secago : typing.Optional[int]

        start : typing.Optional[dt.datetime]

        end : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cot_api.get_all_cot_events(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_cot_events(
            uid, secago=secago, start=start, end=end, request_options=request_options
        )
        return _response.data

    async def get_cot_events_by_time_and_bbox(
        self,
        *,
        start: dt.datetime,
        end: dt.datetime,
        left: typing.Optional[float] = None,
        bottom: typing.Optional[float] = None,
        right: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        start : dt.datetime

        end : dt.datetime

        left : typing.Optional[float]

        bottom : typing.Optional[float]

        right : typing.Optional[float]

        top : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cot_api.get_cot_events_by_time_and_bbox(
                start=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                end=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cot_events_by_time_and_bbox(
            start=start, end=end, left=left, bottom=bottom, right=right, top=top, request_options=request_options
        )
        return _response.data

    async def get_cot_events_by_time_and_bbox1(
        self, *, search: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        search : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cot_api.get_cot_events_by_time_and_bbox1()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cot_events_by_time_and_bbox1(
            search=search, request_options=request_options
        )
        return _response.data
