

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDiagnosticsClient, RawDiagnosticsClient
from .types.create_image_snapshot_response import CreateImageSnapshotResponse
from .types.get_microservice_strace_request_format import GetMicroserviceStraceRequestFormat
from .types.get_microservice_strace_response import GetMicroserviceStraceResponse


OMIT = typing.cast(typing.Any, ...)


class DiagnosticsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDiagnosticsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDiagnosticsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDiagnosticsClient
        """
        return self._raw_client

    def download_image_snapshot(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.diagnostics.download_image_snapshot(
            uuid_="uuid",
        )
        """
        with self._raw_client.download_image_snapshot(uuid_, request_options=request_options) as r:
            yield from r.data

    def create_image_snapshot(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateImageSnapshotResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateImageSnapshotResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.diagnostics.create_image_snapshot(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.create_image_snapshot(uuid_, request_options=request_options)
        return _response.data

    def get_microservice_strace(
        self,
        uuid_: str,
        *,
        format: GetMicroserviceStraceRequestFormat,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetMicroserviceStraceResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        format : GetMicroserviceStraceRequestFormat

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMicroserviceStraceResponse
            Success

        Examples
        --------
        from fern.diagnostics import GetMicroserviceStraceRequestFormat

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.diagnostics.get_microservice_strace(
            uuid_="uuid",
            format=GetMicroserviceStraceRequestFormat.FILE,
        )
        """
        _response = self._raw_client.get_microservice_strace(uuid_, format=format, request_options=request_options)
        return _response.data

    def post_microservice_strace_to_ftp(
        self,
        uuid_: str,
        *,
        ftp_host: typing.Optional[str] = OMIT,
        ftp_port: typing.Optional[float] = OMIT,
        ftp_user: typing.Optional[str] = OMIT,
        ftp_pass: typing.Optional[str] = OMIT,
        ftp_dest_dir: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        ftp_host : typing.Optional[str]

        ftp_port : typing.Optional[float]

        ftp_user : typing.Optional[str]

        ftp_pass : typing.Optional[str]

        ftp_dest_dir : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.diagnostics.post_microservice_strace_to_ftp(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.post_microservice_strace_to_ftp(
            uuid_,
            ftp_host=ftp_host,
            ftp_port=ftp_port,
            ftp_user=ftp_user,
            ftp_pass=ftp_pass,
            ftp_dest_dir=ftp_dest_dir,
            request_options=request_options,
        )
        return _response.data

    def enable_microservice_strace(
        self,
        uuid_: str,
        *,
        enable: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        enable : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.diagnostics.enable_microservice_strace(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.enable_microservice_strace(uuid_, enable=enable, request_options=request_options)
        return _response.data


class AsyncDiagnosticsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDiagnosticsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDiagnosticsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDiagnosticsClient
        """
        return self._raw_client

    async def download_image_snapshot(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.diagnostics.download_image_snapshot(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        async with self._raw_client.download_image_snapshot(uuid_, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def create_image_snapshot(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateImageSnapshotResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateImageSnapshotResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.diagnostics.create_image_snapshot(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_image_snapshot(uuid_, request_options=request_options)
        return _response.data

    async def get_microservice_strace(
        self,
        uuid_: str,
        *,
        format: GetMicroserviceStraceRequestFormat,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetMicroserviceStraceResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        format : GetMicroserviceStraceRequestFormat

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMicroserviceStraceResponse
            Success

        Examples
        --------
        import asyncio

        from fern.diagnostics import GetMicroserviceStraceRequestFormat

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.diagnostics.get_microservice_strace(
                uuid_="uuid",
                format=GetMicroserviceStraceRequestFormat.FILE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_microservice_strace(
            uuid_, format=format, request_options=request_options
        )
        return _response.data

    async def post_microservice_strace_to_ftp(
        self,
        uuid_: str,
        *,
        ftp_host: typing.Optional[str] = OMIT,
        ftp_port: typing.Optional[float] = OMIT,
        ftp_user: typing.Optional[str] = OMIT,
        ftp_pass: typing.Optional[str] = OMIT,
        ftp_dest_dir: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        ftp_host : typing.Optional[str]

        ftp_port : typing.Optional[float]

        ftp_user : typing.Optional[str]

        ftp_pass : typing.Optional[str]

        ftp_dest_dir : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.diagnostics.post_microservice_strace_to_ftp(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_microservice_strace_to_ftp(
            uuid_,
            ftp_host=ftp_host,
            ftp_port=ftp_port,
            ftp_user=ftp_user,
            ftp_pass=ftp_pass,
            ftp_dest_dir=ftp_dest_dir,
            request_options=request_options,
        )
        return _response.data

    async def enable_microservice_strace(
        self,
        uuid_: str,
        *,
        enable: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        enable : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.diagnostics.enable_microservice_strace(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enable_microservice_strace(
            uuid_, enable=enable, request_options=request_options
        )
        return _response.data
