

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawRetentionClient, RawRetentionClient


class RetentionClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRetentionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRetentionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRetentionClient
        """
        return self._raw_client

    def retention_statistics_dry_run(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            stats object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.retention.retention_statistics_dry_run()
        """
        _response = self._raw_client.retention_statistics_dry_run(request_options=request_options)
        return _response.data

    def enforce_retention(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.retention.enforce_retention()
        """
        _response = self._raw_client.enforce_retention(request_options=request_options)
        return _response.data


class AsyncRetentionClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRetentionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRetentionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRetentionClient
        """
        return self._raw_client

    async def retention_statistics_dry_run(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            stats object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.retention.retention_statistics_dry_run()


        asyncio.run(main())
        """
        _response = await self._raw_client.retention_statistics_dry_run(request_options=request_options)
        return _response.data

    async def enforce_retention(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.retention.enforce_retention()


        asyncio.run(main())
        """
        _response = await self._raw_client.enforce_retention(request_options=request_options)
        return _response.data
