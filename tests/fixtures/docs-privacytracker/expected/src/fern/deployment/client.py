

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.deployment_diagnostics import DeploymentDiagnostics
from .raw_client import AsyncRawDeploymentClient, RawDeploymentClient


class DeploymentClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDeploymentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDeploymentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDeploymentClient
        """
        return self._raw_client

    def safe_deployment_diagnostics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeploymentDiagnostics:
        """
        Self-host-friendly summary suitable for the Settings page or a support
        bundle. Never includes annotations, AI keys, or app names.

        On a network-exposed instance this read requires the admin token —
        `/api/deployment/` is one of the gated read prefixes.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeploymentDiagnostics
            Diagnostics payload.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.deployment.safe_deployment_diagnostics()
        """
        _response = self._raw_client.safe_deployment_diagnostics(request_options=request_options)
        return _response.data

    def copy_paste_safe_support_bundle(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Same shape as `/api/deployment/diagnostics` but framed as a single
        copy/paste blob suitable for pasting into a GitHub issue.

        On a network-exposed instance this read requires the admin token —
        `/api/deployment/` is one of the gated read prefixes.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Plain-text bundle.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.deployment.copy_paste_safe_support_bundle()
        """
        _response = self._raw_client.copy_paste_safe_support_bundle(request_options=request_options)
        return _response.data


class AsyncDeploymentClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDeploymentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDeploymentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDeploymentClient
        """
        return self._raw_client

    async def safe_deployment_diagnostics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeploymentDiagnostics:
        """
        Self-host-friendly summary suitable for the Settings page or a support
        bundle. Never includes annotations, AI keys, or app names.

        On a network-exposed instance this read requires the admin token —
        `/api/deployment/` is one of the gated read prefixes.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeploymentDiagnostics
            Diagnostics payload.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.deployment.safe_deployment_diagnostics()


        asyncio.run(main())
        """
        _response = await self._raw_client.safe_deployment_diagnostics(request_options=request_options)
        return _response.data

    async def copy_paste_safe_support_bundle(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Same shape as `/api/deployment/diagnostics` but framed as a single
        copy/paste blob suitable for pasting into a GitHub issue.

        On a network-exposed instance this read requires the admin token —
        `/api/deployment/` is one of the gated read prefixes.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Plain-text bundle.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.deployment.copy_paste_safe_support_bundle()


        asyncio.run(main())
        """
        _response = await self._raw_client.copy_paste_safe_support_bundle(request_options=request_options)
        return _response.data
