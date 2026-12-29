

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.job_spec import JobSpec
from .raw_client import AsyncRawAiClient, RawAiClient


OMIT = typing.cast(typing.Any, ...)


class AiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAiClient
        """
        return self._raw_client

    def parse(self, *, raw_text: str, request_options: typing.Optional[RequestOptions] = None) -> JobSpec:
        """
        Parse a pasted job posting into a structured JobSpec (Parser agent, Claude).

        Parameters
        ----------
        raw_text : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSpec
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai.parse(
            raw_text="rawText",
        )
        """
        _response = self._raw_client.parse(raw_text=raw_text, request_options=request_options)
        return _response.data


class AsyncAiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAiClient
        """
        return self._raw_client

    async def parse(self, *, raw_text: str, request_options: typing.Optional[RequestOptions] = None) -> JobSpec:
        """
        Parse a pasted job posting into a structured JobSpec (Parser agent, Claude).

        Parameters
        ----------
        raw_text : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSpec
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai.parse(
                raw_text="rawText",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.parse(raw_text=raw_text, request_options=request_options)
        return _response.data
