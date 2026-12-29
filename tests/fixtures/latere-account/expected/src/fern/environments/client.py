

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.environments_context import EnvironmentsContext
from .raw_client import AsyncRawEnvironmentsClient, RawEnvironmentsClient


class EnvironmentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEnvironmentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEnvironmentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEnvironmentsClient
        """
        return self._raw_client

    def read_environments_context(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnvironmentsContext:
        """
        The labels a workload or a Secret you create in Environments must carry in the context the token names, and the environment a manifest that names none runs in. Environments refuses a create without these labels, or with another account's, with `403` `forbidden`, so write `tenant.labels` into the `metadata.labels` of every manifest you create, beside labels of your own: `platform.latere.ai/tenant`, `platform.latere.ai/principal` and, in an organization's context, `platform.latere.ai/org`. They change with the context and with nothing else, so one read serves every create in that context. An update to an object keeps the labels it was created with. Any token for the audience reads them, a key narrowed to Environments included.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnvironmentsContext
            The labels for the token's context.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.environments.read_environments_context()
        """
        _response = self._raw_client.read_environments_context(request_options=request_options)
        return _response.data


class AsyncEnvironmentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEnvironmentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEnvironmentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEnvironmentsClient
        """
        return self._raw_client

    async def read_environments_context(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnvironmentsContext:
        """
        The labels a workload or a Secret you create in Environments must carry in the context the token names, and the environment a manifest that names none runs in. Environments refuses a create without these labels, or with another account's, with `403` `forbidden`, so write `tenant.labels` into the `metadata.labels` of every manifest you create, beside labels of your own: `platform.latere.ai/tenant`, `platform.latere.ai/principal` and, in an organization's context, `platform.latere.ai/org`. They change with the context and with nothing else, so one read serves every create in that context. An update to an object keeps the labels it was created with. Any token for the audience reads them, a key narrowed to Environments included.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnvironmentsContext
            The labels for the token's context.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.environments.read_environments_context()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_environments_context(request_options=request_options)
        return _response.data
