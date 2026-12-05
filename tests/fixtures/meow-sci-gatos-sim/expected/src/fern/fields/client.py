

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawFieldsClient, RawFieldsClient
from .types.read_field_request_stream import ReadFieldRequestStream
from .types.write_field_response import WriteFieldResponse


class FieldsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFieldsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFieldsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFieldsClient
        """
        return self._raw_client

    def read_field(
        self,
        path: str,
        *,
        stream: typing.Optional[ReadFieldRequestStream] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Returns the raw value of one field as `text/plain` (with a trailing newline, mirroring the
        `/sim` file convention). With `?stream=1`, instead returns a `text/event-stream` that emits
        the value whenever it changes.

        Parameters
        ----------
        path : str
            The `/sim`-relative path of a single field, e.g. `time/ut`,
            `vessels/by-id/{id}/altitude/radar`, or `vessels/active/ctl/throttle`. The `active` alias
            resolves to the controlled vessel. May contain slashes.

        stream : typing.Optional[ReadFieldRequestStream]
            When `1`, return an SSE feed of the value on change instead of a single read.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            The raw field value (or an SSE feed when `?stream=1`).

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.fields.read_field(
            path="path",
        )
        """
        _response = self._raw_client.read_field(path, stream=stream, request_options=request_options)
        return _response.data

    def write_field(self, path: str, *, request_options: typing.Optional[RequestOptions] = None) -> WriteFieldResponse:
        """
        Writes one field — the `echo value > file` shape. Control and debug fields actuate
        immediately; on failure the body's `write(2)`-equivalent errno is returned. Read-only fields
        return `403 EACCES`.

        Parameters
        ----------
        path : str
            The `/sim`-relative path of a single field, e.g. `time/ut`,
            `vessels/by-id/{id}/altitude/radar`, or `vessels/active/ctl/throttle`. The `active` alias
            resolves to the controlled vessel. May contain slashes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WriteFieldResponse
            The command succeeded.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.fields.write_field(
            path="vessels/active/altitude/radar",
        )
        """
        _response = self._raw_client.write_field(path, request_options=request_options)
        return _response.data


class AsyncFieldsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFieldsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFieldsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFieldsClient
        """
        return self._raw_client

    async def read_field(
        self,
        path: str,
        *,
        stream: typing.Optional[ReadFieldRequestStream] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Returns the raw value of one field as `text/plain` (with a trailing newline, mirroring the
        `/sim` file convention). With `?stream=1`, instead returns a `text/event-stream` that emits
        the value whenever it changes.

        Parameters
        ----------
        path : str
            The `/sim`-relative path of a single field, e.g. `time/ut`,
            `vessels/by-id/{id}/altitude/radar`, or `vessels/active/ctl/throttle`. The `active` alias
            resolves to the controlled vessel. May contain slashes.

        stream : typing.Optional[ReadFieldRequestStream]
            When `1`, return an SSE feed of the value on change instead of a single read.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            The raw field value (or an SSE feed when `?stream=1`).

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.fields.read_field(
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_field(path, stream=stream, request_options=request_options)
        return _response.data

    async def write_field(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WriteFieldResponse:
        """
        Writes one field — the `echo value > file` shape. Control and debug fields actuate
        immediately; on failure the body's `write(2)`-equivalent errno is returned. Read-only fields
        return `403 EACCES`.

        Parameters
        ----------
        path : str
            The `/sim`-relative path of a single field, e.g. `time/ut`,
            `vessels/by-id/{id}/altitude/radar`, or `vessels/active/ctl/throttle`. The `active` alias
            resolves to the controlled vessel. May contain slashes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WriteFieldResponse
            The command succeeded.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.fields.write_field(
                path="vessels/active/altitude/radar",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.write_field(path, request_options=request_options)
        return _response.data
