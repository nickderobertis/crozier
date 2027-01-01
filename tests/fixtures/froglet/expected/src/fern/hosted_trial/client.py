

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawHostedTrialClient, RawHostedTrialClient
from .types.get_hosted_trial_preflight_response import GetHostedTrialPreflightResponse


class HostedTrialClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHostedTrialClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHostedTrialClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHostedTrialClient
        """
        return self._raw_client

    def get_hosted_trial_preflight(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetHostedTrialPreflightResponse:
        """
        Returns the client capabilities, authorized scope, and demo-service boundary required to run the public hosted proof. This endpoint is intended for LLM and MCP clients before they mint a session token. It does not require a session bearer token, but public origin deployments may gate it behind the hosted-trial worker/origin secret.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHostedTrialPreflightResponse
            Hosted trial preflight metadata.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hosted_trial.get_hosted_trial_preflight()
        """
        _response = self._raw_client.get_hosted_trial_preflight(request_options=request_options)
        return _response.data


class AsyncHostedTrialClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHostedTrialClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHostedTrialClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHostedTrialClient
        """
        return self._raw_client

    async def get_hosted_trial_preflight(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetHostedTrialPreflightResponse:
        """
        Returns the client capabilities, authorized scope, and demo-service boundary required to run the public hosted proof. This endpoint is intended for LLM and MCP clients before they mint a session token. It does not require a session bearer token, but public origin deployments may gate it behind the hosted-trial worker/origin secret.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetHostedTrialPreflightResponse
            Hosted trial preflight metadata.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hosted_trial.get_hosted_trial_preflight()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hosted_trial_preflight(request_options=request_options)
        return _response.data
