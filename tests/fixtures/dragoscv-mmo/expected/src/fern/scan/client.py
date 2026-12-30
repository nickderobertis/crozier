

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.success import Success
from .raw_client import AsyncRawScanClient, RawScanClient
from .types.get_scan_job_response import GetScanJobResponse
from .types.list_scan_jobs_response import ListScanJobsResponse
from .types.start_scan_request_kind import StartScanRequestKind
from .types.start_scan_response import StartScanResponse


OMIT = typing.cast(typing.Any, ...)


class ScanClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawScanClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawScanClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawScanClient
        """
        return self._raw_client

    def start_scan(
        self,
        *,
        folder: str,
        kind: typing.Optional[StartScanRequestKind] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StartScanResponse:
        """
        Rate limited to 60 requests per hour per IP.

        Parameters
        ----------
        folder : str

        kind : typing.Optional[StartScanRequestKind]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StartScanResponse
            Job queued

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.scan.start_scan(
            folder="folder",
        )
        """
        _response = self._raw_client.start_scan(folder=folder, kind=kind, request_options=request_options)
        return _response.data

    def list_scan_jobs(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListScanJobsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListScanJobsResponse
            Jobs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.scan.list_scan_jobs()
        """
        _response = self._raw_client.list_scan_jobs(request_options=request_options)
        return _response.data

    def get_scan_job(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> GetScanJobResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetScanJobResponse
            Job

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.scan.get_scan_job(
            id="id",
        )
        """
        _response = self._raw_client.get_scan_job(id, request_options=request_options)
        return _response.data

    def ack_scan_job(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Acknowledged

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.scan.ack_scan_job(
            id="id",
        )
        """
        _response = self._raw_client.ack_scan_job(id, request_options=request_options)
        return _response.data


class AsyncScanClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawScanClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawScanClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawScanClient
        """
        return self._raw_client

    async def start_scan(
        self,
        *,
        folder: str,
        kind: typing.Optional[StartScanRequestKind] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StartScanResponse:
        """
        Rate limited to 60 requests per hour per IP.

        Parameters
        ----------
        folder : str

        kind : typing.Optional[StartScanRequestKind]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StartScanResponse
            Job queued

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.scan.start_scan(
                folder="folder",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_scan(folder=folder, kind=kind, request_options=request_options)
        return _response.data

    async def list_scan_jobs(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListScanJobsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListScanJobsResponse
            Jobs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.scan.list_scan_jobs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_scan_jobs(request_options=request_options)
        return _response.data

    async def get_scan_job(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetScanJobResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetScanJobResponse
            Job

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.scan.get_scan_job(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_scan_job(id, request_options=request_options)
        return _response.data

    async def ack_scan_job(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Acknowledged

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.scan.ack_scan_job(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ack_scan_job(id, request_options=request_options)
        return _response.data
