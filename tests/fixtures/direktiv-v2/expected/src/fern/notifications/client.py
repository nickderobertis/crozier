

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawNotificationsClient, RawNotificationsClient
from .types.get_api_v2namespaces_namespace_notifications_response import (
    GetApiV2NamespacesNamespaceNotificationsResponse,
)


class NotificationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNotificationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNotificationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNotificationsClient
        """
        return self._raw_client

    def gets_all_notifications_in_a_namespace(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceNotificationsResponse:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceNotificationsResponse
            list of notifications

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.notifications.gets_all_notifications_in_a_namespace(
            namespace="namespace",
        )
        """
        _response = self._raw_client.gets_all_notifications_in_a_namespace(namespace, request_options=request_options)
        return _response.data


class AsyncNotificationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNotificationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNotificationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNotificationsClient
        """
        return self._raw_client

    async def gets_all_notifications_in_a_namespace(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceNotificationsResponse:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceNotificationsResponse
            list of notifications

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.notifications.gets_all_notifications_in_a_namespace(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.gets_all_notifications_in_a_namespace(
            namespace, request_options=request_options
        )
        return _response.data
