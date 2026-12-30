

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawSyncsClient, RawSyncsClient
from .types.get_api_v2namespaces_namespace_syncs_response import GetApiV2NamespacesNamespaceSyncsResponse
from .types.post_api_v2namespaces_namespace_syncs_response import PostApiV2NamespacesNamespaceSyncsResponse


class SyncsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSyncsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSyncsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSyncsClient
        """
        return self._raw_client

    def gets_all_direktiv_namespace_mirroring_syncs(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceSyncsResponse:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceSyncsResponse
            list of direktiv namespace mirroring syncs processes

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.syncs.gets_all_direktiv_namespace_mirroring_syncs(
            namespace="namespace",
        )
        """
        _response = self._raw_client.gets_all_direktiv_namespace_mirroring_syncs(
            namespace, request_options=request_options
        )
        return _response.data

    def creates_trigger_a_new_namespace_mirroring_sync(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostApiV2NamespacesNamespaceSyncsResponse:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV2NamespacesNamespaceSyncsResponse
            data of the created direktiv namespace mirroring sync status

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.syncs.creates_trigger_a_new_namespace_mirroring_sync(
            namespace="namespace",
        )
        """
        _response = self._raw_client.creates_trigger_a_new_namespace_mirroring_sync(
            namespace, request_options=request_options
        )
        return _response.data


class AsyncSyncsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSyncsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSyncsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSyncsClient
        """
        return self._raw_client

    async def gets_all_direktiv_namespace_mirroring_syncs(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceSyncsResponse:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceSyncsResponse
            list of direktiv namespace mirroring syncs processes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.syncs.gets_all_direktiv_namespace_mirroring_syncs(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.gets_all_direktiv_namespace_mirroring_syncs(
            namespace, request_options=request_options
        )
        return _response.data

    async def creates_trigger_a_new_namespace_mirroring_sync(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostApiV2NamespacesNamespaceSyncsResponse:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV2NamespacesNamespaceSyncsResponse
            data of the created direktiv namespace mirroring sync status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.syncs.creates_trigger_a_new_namespace_mirroring_sync(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.creates_trigger_a_new_namespace_mirroring_sync(
            namespace, request_options=request_options
        )
        return _response.data
