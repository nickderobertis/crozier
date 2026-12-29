

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawIssueConfigurationsClient, RawIssueConfigurationsClient


class IssueConfigurationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawIssueConfigurationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawIssueConfigurationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawIssueConfigurationsClient
        """
        return self._raw_client

    def issue_configuration_controller_get_context(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieves JSON-LD context document for the given issue configuration

        Parameters
        ----------
        id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.issue_configurations.issue_configuration_controller_get_context(
            id="id",
        )
        """
        _response = self._raw_client.issue_configuration_controller_get_context(id, request_options=request_options)
        return _response.data

    def issue_configuration_controller_get_background_image(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Retrieves background image for the given issue configuration, if available

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.issue_configurations.issue_configuration_controller_get_background_image(
            id="id",
        )
        """
        with self._raw_client.issue_configuration_controller_get_background_image(
            id, request_options=request_options
        ) as r:
            yield from r.data


class AsyncIssueConfigurationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawIssueConfigurationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawIssueConfigurationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawIssueConfigurationsClient
        """
        return self._raw_client

    async def issue_configuration_controller_get_context(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieves JSON-LD context document for the given issue configuration

        Parameters
        ----------
        id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.issue_configurations.issue_configuration_controller_get_context(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issue_configuration_controller_get_context(
            id, request_options=request_options
        )
        return _response.data

    async def issue_configuration_controller_get_background_image(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Retrieves background image for the given issue configuration, if available

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.issue_configurations.issue_configuration_controller_get_background_image(
                id="id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.issue_configuration_controller_get_background_image(
            id, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk
