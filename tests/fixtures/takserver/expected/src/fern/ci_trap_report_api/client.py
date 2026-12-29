

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawCiTrapReportApiClient, RawCiTrapReportApiClient


OMIT = typing.cast(typing.Any, ...)


class CiTrapReportApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCiTrapReportApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCiTrapReportApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCiTrapReportApiClient
        """
        return self._raw_client

    def get_report(self, id: str, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        id : str

        client_uid : str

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
        client.ci_trap_report_api.get_report(
            id="id",
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.get_report(id, client_uid=client_uid, request_options=request_options)
        return _response.data

    def put_report(
        self, id: str, *, client_uid: str, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        id : str

        client_uid : str

        request : str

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
        client.ci_trap_report_api.put_report(
            id="id",
            client_uid="clientUid",
            request="string",
        )
        """
        _response = self._raw_client.put_report(
            id, client_uid=client_uid, request=request, request_options=request_options
        )
        return _response.data

    def delete_report(
        self, id: str, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        id : str

        client_uid : str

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
        client.ci_trap_report_api.delete_report(
            id="id",
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.delete_report(id, client_uid=client_uid, request_options=request_options)
        return _response.data

    def search_reports(
        self,
        *,
        keywords: typing.Optional[str] = None,
        bbox: typing.Optional[str] = None,
        start_time: typing.Optional[str] = None,
        end_time: typing.Optional[str] = None,
        max_report_count: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        callsign: typing.Optional[str] = None,
        subscribe: typing.Optional[str] = None,
        client_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        keywords : typing.Optional[str]

        bbox : typing.Optional[str]

        start_time : typing.Optional[str]

        end_time : typing.Optional[str]

        max_report_count : typing.Optional[str]

        type : typing.Optional[str]

        callsign : typing.Optional[str]

        subscribe : typing.Optional[str]

        client_uid : typing.Optional[str]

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
        client.ci_trap_report_api.search_reports()
        """
        _response = self._raw_client.search_reports(
            keywords=keywords,
            bbox=bbox,
            start_time=start_time,
            end_time=end_time,
            max_report_count=max_report_count,
            type=type,
            callsign=callsign,
            subscribe=subscribe,
            client_uid=client_uid,
            request_options=request_options,
        )
        return _response.data

    def post_report(
        self, *, client_uid: str, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        client_uid : str

        request : str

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
        client.ci_trap_report_api.post_report(
            client_uid="clientUid",
            request="string",
        )
        """
        _response = self._raw_client.post_report(
            client_uid=client_uid, request=request, request_options=request_options
        )
        return _response.data

    def add_attachment(
        self, id: str, *, client_uid: str, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        id : str

        client_uid : str

        request : str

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
        client.ci_trap_report_api.add_attachment(
            id="id",
            client_uid="clientUid",
            request="string",
        )
        """
        _response = self._raw_client.add_attachment(
            id, client_uid=client_uid, request=request, request_options=request_options
        )
        return _response.data


class AsyncCiTrapReportApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCiTrapReportApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCiTrapReportApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCiTrapReportApiClient
        """
        return self._raw_client

    async def get_report(
        self, id: str, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        id : str

        client_uid : str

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
            await client.ci_trap_report_api.get_report(
                id="id",
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_report(id, client_uid=client_uid, request_options=request_options)
        return _response.data

    async def put_report(
        self, id: str, *, client_uid: str, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        id : str

        client_uid : str

        request : str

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
            await client.ci_trap_report_api.put_report(
                id="id",
                client_uid="clientUid",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_report(
            id, client_uid=client_uid, request=request, request_options=request_options
        )
        return _response.data

    async def delete_report(
        self, id: str, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        id : str

        client_uid : str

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
            await client.ci_trap_report_api.delete_report(
                id="id",
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_report(id, client_uid=client_uid, request_options=request_options)
        return _response.data

    async def search_reports(
        self,
        *,
        keywords: typing.Optional[str] = None,
        bbox: typing.Optional[str] = None,
        start_time: typing.Optional[str] = None,
        end_time: typing.Optional[str] = None,
        max_report_count: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        callsign: typing.Optional[str] = None,
        subscribe: typing.Optional[str] = None,
        client_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        keywords : typing.Optional[str]

        bbox : typing.Optional[str]

        start_time : typing.Optional[str]

        end_time : typing.Optional[str]

        max_report_count : typing.Optional[str]

        type : typing.Optional[str]

        callsign : typing.Optional[str]

        subscribe : typing.Optional[str]

        client_uid : typing.Optional[str]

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
            await client.ci_trap_report_api.search_reports()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_reports(
            keywords=keywords,
            bbox=bbox,
            start_time=start_time,
            end_time=end_time,
            max_report_count=max_report_count,
            type=type,
            callsign=callsign,
            subscribe=subscribe,
            client_uid=client_uid,
            request_options=request_options,
        )
        return _response.data

    async def post_report(
        self, *, client_uid: str, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        client_uid : str

        request : str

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
            await client.ci_trap_report_api.post_report(
                client_uid="clientUid",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_report(
            client_uid=client_uid, request=request, request_options=request_options
        )
        return _response.data

    async def add_attachment(
        self, id: str, *, client_uid: str, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        id : str

        client_uid : str

        request : str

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
            await client.ci_trap_report_api.add_attachment(
                id="id",
                client_uid="clientUid",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_attachment(
            id, client_uid=client_uid, request=request, request_options=request_options
        )
        return _response.data
