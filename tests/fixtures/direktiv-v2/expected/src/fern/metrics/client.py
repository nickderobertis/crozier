

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMetricsClient, RawMetricsClient
from .types.get_api_v2namespaces_namespace_metrics_instance_response import (
    GetApiV2NamespacesNamespaceMetricsInstanceResponse,
)


class MetricsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMetricsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMetricsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMetricsClient
        """
        return self._raw_client

    def gets_all_notifications_in_a_namespace(
        self, namespace: str, *, workflow_path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceMetricsInstanceResponse:
        """
        Parameters
        ----------
        namespace : str

        workflow_path : str
            Defined which workflow the instances will be related to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceMetricsInstanceResponse
            Workflow instance metrics.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.metrics.gets_all_notifications_in_a_namespace(
            namespace="namespace",
            workflow_path="workflowPath",
        )
        """
        _response = self._raw_client.gets_all_notifications_in_a_namespace(
            namespace, workflow_path=workflow_path, request_options=request_options
        )
        return _response.data


class AsyncMetricsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMetricsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMetricsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMetricsClient
        """
        return self._raw_client

    async def gets_all_notifications_in_a_namespace(
        self, namespace: str, *, workflow_path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceMetricsInstanceResponse:
        """
        Parameters
        ----------
        namespace : str

        workflow_path : str
            Defined which workflow the instances will be related to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceMetricsInstanceResponse
            Workflow instance metrics.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.metrics.gets_all_notifications_in_a_namespace(
                namespace="namespace",
                workflow_path="workflowPath",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.gets_all_notifications_in_a_namespace(
            namespace, workflow_path=workflow_path, request_options=request_options
        )
        return _response.data
