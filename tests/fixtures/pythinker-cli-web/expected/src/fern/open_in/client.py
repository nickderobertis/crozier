

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.open_in_response import OpenInResponse
from .raw_client import AsyncRawOpenInClient, RawOpenInClient
from .types.open_in_request_app import OpenInRequestApp


OMIT = typing.cast(typing.Any, ...)


class OpenInClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOpenInClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOpenInClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOpenInClient
        """
        return self._raw_client

    def open_in(
        self, *, app: OpenInRequestApp, path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> OpenInResponse:
        """
        Parameters
        ----------
        app : OpenInRequestApp

        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OpenInResponse
            Successful Response

        Examples
        --------
        from fern.open_in import OpenInRequestApp

        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.open_in.open_in(
            app=OpenInRequestApp.FINDER,
            path="path",
        )
        """
        _response = self._raw_client.open_in(app=app, path=path, request_options=request_options)
        return _response.data


class AsyncOpenInClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOpenInClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOpenInClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOpenInClient
        """
        return self._raw_client

    async def open_in(
        self, *, app: OpenInRequestApp, path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> OpenInResponse:
        """
        Parameters
        ----------
        app : OpenInRequestApp

        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OpenInResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern.open_in import OpenInRequestApp

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.open_in.open_in(
                app=OpenInRequestApp.FINDER,
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.open_in(app=app, path=path, request_options=request_options)
        return _response.data
