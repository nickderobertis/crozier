

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.restart_outcome import RestartOutcome
from .raw_client import AsyncRawAdminClient, RawAdminClient
from .types.restart_ingestion_request_from_block import RestartIngestionRequestFromBlock


class AdminClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAdminClient
        """
        return self._raw_client

    def restart_ingestion(
        self,
        *,
        from_block: typing.Optional[RestartIngestionRequestFromBlock] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestartOutcome:
        """
        Tears down the running ingestion loop and starts a fresh one via the same retry-with-backoff helper used at boot. With `?fromBlock=0`, also drops every table in the central projection list so the rebuild starts from `START_BLOCK`. The bidders, banks, and operation-attempt audit tables are preserved systems of record. Returns once `loopRunning=true` or after a 5s timeout; the operator UI polls `/v1/health` to track the rest of the rebuild.

        Parameters
        ----------
        from_block : typing.Optional[RestartIngestionRequestFromBlock]
            Set to `0` to drop the projection before restarting (destructive — operator UI gates with a type-to-confirm phrase). Any other value, or absent, performs a plain restart without touching the projection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RestartOutcome
            Restart completed within the timeout; payload reflects post-restart state.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.admin.restart_ingestion()
        """
        _response = self._raw_client.restart_ingestion(from_block=from_block, request_options=request_options)
        return _response.data


class AsyncAdminClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAdminClient
        """
        return self._raw_client

    async def restart_ingestion(
        self,
        *,
        from_block: typing.Optional[RestartIngestionRequestFromBlock] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestartOutcome:
        """
        Tears down the running ingestion loop and starts a fresh one via the same retry-with-backoff helper used at boot. With `?fromBlock=0`, also drops every table in the central projection list so the rebuild starts from `START_BLOCK`. The bidders, banks, and operation-attempt audit tables are preserved systems of record. Returns once `loopRunning=true` or after a 5s timeout; the operator UI polls `/v1/health` to track the rest of the rebuild.

        Parameters
        ----------
        from_block : typing.Optional[RestartIngestionRequestFromBlock]
            Set to `0` to drop the projection before restarting (destructive — operator UI gates with a type-to-confirm phrase). Any other value, or absent, performs a plain restart without touching the projection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RestartOutcome
            Restart completed within the timeout; payload reflects post-restart state.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.admin.restart_ingestion()


        asyncio.run(main())
        """
        _response = await self._raw_client.restart_ingestion(from_block=from_block, request_options=request_options)
        return _response.data
