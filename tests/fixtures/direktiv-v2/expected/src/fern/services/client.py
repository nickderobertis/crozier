

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawServicesClient, RawServicesClient
from .types.get_api_v2namespaces_namespace_services_response import GetApiV2NamespacesNamespaceServicesResponse
from .types.get_api_v2namespaces_namespace_services_service_id_pods_response import (
    GetApiV2NamespacesNamespaceServicesServiceIdPodsResponse,
)


class ServicesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawServicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawServicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawServicesClient
        """
        return self._raw_client

    def get_all_services(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceServicesResponse:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceServicesResponse
            Services list returned

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.services.get_all_services(
            namespace="namespace",
        )
        """
        _response = self._raw_client.get_all_services(namespace, request_options=request_options)
        return _response.data

    def get_all_pods_for_a_given_service(
        self, namespace: str, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceServicesServiceIdPodsResponse:
        """
        Parameters
        ----------
        namespace : str

        service_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceServicesServiceIdPodsResponse
            Pods list returned

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.services.get_all_pods_for_a_given_service(
            namespace="namespace",
            service_id="serviceID",
        )
        """
        _response = self._raw_client.get_all_pods_for_a_given_service(
            namespace, service_id, request_options=request_options
        )
        return _response.data

    def stream_logs_for_a_given_pod(
        self, namespace: str, service_id: str, pod_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

        service_id : str

        pod_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.services.stream_logs_for_a_given_pod(
            namespace="namespace",
            service_id="serviceID",
            pod_id="podID",
        )
        """
        _response = self._raw_client.stream_logs_for_a_given_pod(
            namespace, service_id, pod_id, request_options=request_options
        )
        return _response.data

    def rebuilds_service(
        self, namespace: str, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

        service_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.services.rebuilds_service(
            namespace="namespace",
            service_id="serviceID",
        )
        """
        _response = self._raw_client.rebuilds_service(namespace, service_id, request_options=request_options)
        return _response.data


class AsyncServicesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawServicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawServicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawServicesClient
        """
        return self._raw_client

    async def get_all_services(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceServicesResponse:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceServicesResponse
            Services list returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.services.get_all_services(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_services(namespace, request_options=request_options)
        return _response.data

    async def get_all_pods_for_a_given_service(
        self, namespace: str, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceServicesServiceIdPodsResponse:
        """
        Parameters
        ----------
        namespace : str

        service_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceServicesServiceIdPodsResponse
            Pods list returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.services.get_all_pods_for_a_given_service(
                namespace="namespace",
                service_id="serviceID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_pods_for_a_given_service(
            namespace, service_id, request_options=request_options
        )
        return _response.data

    async def stream_logs_for_a_given_pod(
        self, namespace: str, service_id: str, pod_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

        service_id : str

        pod_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.services.stream_logs_for_a_given_pod(
                namespace="namespace",
                service_id="serviceID",
                pod_id="podID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stream_logs_for_a_given_pod(
            namespace, service_id, pod_id, request_options=request_options
        )
        return _response.data

    async def rebuilds_service(
        self, namespace: str, service_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

        service_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.services.rebuilds_service(
                namespace="namespace",
                service_id="serviceID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rebuilds_service(namespace, service_id, request_options=request_options)
        return _response.data
