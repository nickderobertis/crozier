

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_run import CreateRun
from ..types.create_run_metadata import CreateRunMetadata
from .raw_client import AsyncRawRunsClient, RawRunsClient


OMIT = typing.cast(typing.Any, ...)


class RunsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRunsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRunsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRunsClient
        """
        return self._raw_client

    def create(
        self,
        *,
        run_id: str,
        name: typing.Optional[str] = OMIT,
        metadata: typing.Optional[CreateRunMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateRun:
        """
        Create a new Agent Run.

        Parameters
        ----------
        run_id : str

        name : typing.Optional[str]

        metadata : typing.Optional[CreateRunMetadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateRun


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.runs.create(
            run_id="run_id",
        )
        """
        _response = self._raw_client.create(
            run_id=run_id, name=name, metadata=metadata, request_options=request_options
        )
        return _response.data


class AsyncRunsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRunsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRunsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRunsClient
        """
        return self._raw_client

    async def create(
        self,
        *,
        run_id: str,
        name: typing.Optional[str] = OMIT,
        metadata: typing.Optional[CreateRunMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateRun:
        """
        Create a new Agent Run.

        Parameters
        ----------
        run_id : str

        name : typing.Optional[str]

        metadata : typing.Optional[CreateRunMetadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateRun


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.create(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            run_id=run_id, name=name, metadata=metadata, request_options=request_options
        )
        return _response.data
