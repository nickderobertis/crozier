

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawUploadClient, RawUploadClient
from .types.six_d7520b40260c0883693d3d1282dab29response import SixD7520B40260C0883693D3D1282Dab29Response


OMIT = typing.cast(typing.Any, ...)


class UploadClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUploadClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUploadClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUploadClient
        """
        return self._raw_client

    def _6d7520b40260c0883693d3d1282dab29(
        self, *, file: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> SixD7520B40260C0883693D3D1282Dab29Response:
        """
        Parameters
        ----------
        file : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SixD7520B40260C0883693D3D1282Dab29Response
            File uploaded successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.upload._6d7520b40260c0883693d3d1282dab29()
        """
        _response = self._raw_client._6d7520b40260c0883693d3d1282dab29(file=file, request_options=request_options)
        return _response.data

    def f8f10c65257845b8588459017972d7ef(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the file to be retrieved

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
        client.upload.f8f10c65257845b8588459017972d7ef(
            id=1,
        )
        """
        _response = self._raw_client.f8f10c65257845b8588459017972d7ef(id, request_options=request_options)
        return _response.data

    def _1db9f4f94f92c5ce7ebacdc8c04f165c(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the file to be deleted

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
        client.upload._1db9f4f94f92c5ce7ebacdc8c04f165c(
            id=1,
        )
        """
        _response = self._raw_client._1db9f4f94f92c5ce7ebacdc8c04f165c(id, request_options=request_options)
        return _response.data


class AsyncUploadClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUploadClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUploadClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUploadClient
        """
        return self._raw_client

    async def _6d7520b40260c0883693d3d1282dab29(
        self, *, file: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> SixD7520B40260C0883693D3D1282Dab29Response:
        """
        Parameters
        ----------
        file : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SixD7520B40260C0883693D3D1282Dab29Response
            File uploaded successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.upload._6d7520b40260c0883693d3d1282dab29()


        asyncio.run(main())
        """
        _response = await self._raw_client._6d7520b40260c0883693d3d1282dab29(file=file, request_options=request_options)
        return _response.data

    async def f8f10c65257845b8588459017972d7ef(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the file to be retrieved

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
            await client.upload.f8f10c65257845b8588459017972d7ef(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.f8f10c65257845b8588459017972d7ef(id, request_options=request_options)
        return _response.data

    async def _1db9f4f94f92c5ce7ebacdc8c04f165c(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the file to be deleted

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
            await client.upload._1db9f4f94f92c5ce7ebacdc8c04f165c(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._1db9f4f94f92c5ce7ebacdc8c04f165c(id, request_options=request_options)
        return _response.data
