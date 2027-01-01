

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_app import CreateApp
from ..types.create_app_metadata import CreateAppMetadata
from .raw_client import AsyncRawAppsClient, RawAppsClient


OMIT = typing.cast(typing.Any, ...)


class AppsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAppsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAppsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAppsClient
        """
        return self._raw_client

    def create(
        self,
        *,
        app_id: str,
        name: typing.Optional[str] = OMIT,
        metadata: typing.Optional[CreateAppMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateApp:
        """
        Create a new App.

        Parameters
        ----------
        app_id : str

        name : typing.Optional[str]

        metadata : typing.Optional[CreateAppMetadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateApp


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.apps.create(
            app_id="app_id",
        )
        """
        _response = self._raw_client.create(
            app_id=app_id, name=name, metadata=metadata, request_options=request_options
        )
        return _response.data


class AsyncAppsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAppsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAppsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAppsClient
        """
        return self._raw_client

    async def create(
        self,
        *,
        app_id: str,
        name: typing.Optional[str] = OMIT,
        metadata: typing.Optional[CreateAppMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateApp:
        """
        Create a new App.

        Parameters
        ----------
        app_id : str

        name : typing.Optional[str]

        metadata : typing.Optional[CreateAppMetadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateApp


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.apps.create(
                app_id="app_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            app_id=app_id, name=name, metadata=metadata, request_options=request_options
        )
        return _response.data
