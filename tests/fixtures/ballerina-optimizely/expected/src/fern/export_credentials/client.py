

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.e3credentials import E3Credentials
from .raw_client import AsyncRawExportCredentialsClient, RawExportCredentialsClient


class ExportCredentialsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExportCredentialsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExportCredentialsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExportCredentialsClient
        """
        return self._raw_client

    def get_enriched_events_export_credentials(
        self, *, duration: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> E3Credentials:
        """
        Get aws credentials to access & export enriched events dataset

        Parameters
        ----------
        duration : typing.Optional[str]
            Duration of the aws credentials token. Please use [H,h] for hours or [M,m] for minutes. Minimum is 15m and Maximum is 1h. Usage 1h.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        E3Credentials
            Return aws credentials

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.export_credentials.get_enriched_events_export_credentials()
        """
        _response = self._raw_client.get_enriched_events_export_credentials(
            duration=duration, request_options=request_options
        )
        return _response.data


class AsyncExportCredentialsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExportCredentialsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExportCredentialsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExportCredentialsClient
        """
        return self._raw_client

    async def get_enriched_events_export_credentials(
        self, *, duration: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> E3Credentials:
        """
        Get aws credentials to access & export enriched events dataset

        Parameters
        ----------
        duration : typing.Optional[str]
            Duration of the aws credentials token. Please use [H,h] for hours or [M,m] for minutes. Minimum is 15m and Maximum is 1h. Usage 1h.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        E3Credentials
            Return aws credentials

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.export_credentials.get_enriched_events_export_credentials()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_enriched_events_export_credentials(
            duration=duration, request_options=request_options
        )
        return _response.data
