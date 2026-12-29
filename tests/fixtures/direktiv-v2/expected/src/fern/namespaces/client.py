

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawNamespacesClient, RawNamespacesClient
from .types.get_api_v2namespaces_namespace_response import GetApiV2NamespacesNamespaceResponse
from .types.get_api_v2namespaces_response import GetApiV2NamespacesResponse
from .types.patch_api_v2namespaces_namespace_request_mirror import PatchApiV2NamespacesNamespaceRequestMirror
from .types.patch_api_v2namespaces_namespace_response import PatchApiV2NamespacesNamespaceResponse
from .types.post_api_v2namespaces_request_mirror import PostApiV2NamespacesRequestMirror
from .types.post_api_v2namespaces_response import PostApiV2NamespacesResponse


OMIT = typing.cast(typing.Any, ...)


class NamespacesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNamespacesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNamespacesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNamespacesClient
        """
        return self._raw_client

    def list_all_direktiv_namespaces(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesResponse
            list of direktiv namespaces

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.namespaces.list_all_direktiv_namespaces()
        """
        _response = self._raw_client.list_all_direktiv_namespaces(request_options=request_options)
        return _response.data

    def creates_a_new_direktiv_namespace(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        mirror: typing.Optional[PostApiV2NamespacesRequestMirror] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiV2NamespacesResponse:
        """
        Parameters
        ----------
        name : typing.Optional[str]
            a unique name string of the namespace

        mirror : typing.Optional[PostApiV2NamespacesRequestMirror]
            git mirror settings associated with the namespace (only with git mirrored namespace). Null value means this is a none mirrored (ordinary) namespace

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV2NamespacesResponse
            data of the created direktiv namespace

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.namespaces.creates_a_new_direktiv_namespace()
        """
        _response = self._raw_client.creates_a_new_direktiv_namespace(
            name=name, mirror=mirror, request_options=request_options
        )
        return _response.data

    def fetches_a_direktiv_namespace(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceResponse:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceResponse
            data of the direktiv  namespace

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.namespaces.fetches_a_direktiv_namespace(
            namespace="namespace",
        )
        """
        _response = self._raw_client.fetches_a_direktiv_namespace(namespace, request_options=request_options)
        return _response.data

    def removes_a_direktiv_namespace_and_all_related_resources(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.namespaces.removes_a_direktiv_namespace_and_all_related_resources(
            namespace="namespace",
        )
        """
        _response = self._raw_client.removes_a_direktiv_namespace_and_all_related_resources(
            namespace, request_options=request_options
        )
        return _response.data

    def patches_a_direktiv_namespace(
        self,
        namespace: str,
        *,
        mirror: typing.Optional[PatchApiV2NamespacesNamespaceRequestMirror] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchApiV2NamespacesNamespaceResponse:
        """
        Parameters
        ----------
        namespace : str

        mirror : typing.Optional[PatchApiV2NamespacesNamespaceRequestMirror]
            git mirror settings associated with the namespace (only with git mirrored namespace). Null value means this is a none mirrored (ordinary) namespace

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchApiV2NamespacesNamespaceResponse
            data of the updated direktiv namespace

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.namespaces.patches_a_direktiv_namespace(
            namespace="namespace",
        )
        """
        _response = self._raw_client.patches_a_direktiv_namespace(
            namespace, mirror=mirror, request_options=request_options
        )
        return _response.data


class AsyncNamespacesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNamespacesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNamespacesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNamespacesClient
        """
        return self._raw_client

    async def list_all_direktiv_namespaces(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesResponse
            list of direktiv namespaces

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.namespaces.list_all_direktiv_namespaces()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_direktiv_namespaces(request_options=request_options)
        return _response.data

    async def creates_a_new_direktiv_namespace(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        mirror: typing.Optional[PostApiV2NamespacesRequestMirror] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiV2NamespacesResponse:
        """
        Parameters
        ----------
        name : typing.Optional[str]
            a unique name string of the namespace

        mirror : typing.Optional[PostApiV2NamespacesRequestMirror]
            git mirror settings associated with the namespace (only with git mirrored namespace). Null value means this is a none mirrored (ordinary) namespace

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV2NamespacesResponse
            data of the created direktiv namespace

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.namespaces.creates_a_new_direktiv_namespace()


        asyncio.run(main())
        """
        _response = await self._raw_client.creates_a_new_direktiv_namespace(
            name=name, mirror=mirror, request_options=request_options
        )
        return _response.data

    async def fetches_a_direktiv_namespace(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceResponse:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceResponse
            data of the direktiv  namespace

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.namespaces.fetches_a_direktiv_namespace(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.fetches_a_direktiv_namespace(namespace, request_options=request_options)
        return _response.data

    async def removes_a_direktiv_namespace_and_all_related_resources(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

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
            await client.namespaces.removes_a_direktiv_namespace_and_all_related_resources(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.removes_a_direktiv_namespace_and_all_related_resources(
            namespace, request_options=request_options
        )
        return _response.data

    async def patches_a_direktiv_namespace(
        self,
        namespace: str,
        *,
        mirror: typing.Optional[PatchApiV2NamespacesNamespaceRequestMirror] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchApiV2NamespacesNamespaceResponse:
        """
        Parameters
        ----------
        namespace : str

        mirror : typing.Optional[PatchApiV2NamespacesNamespaceRequestMirror]
            git mirror settings associated with the namespace (only with git mirrored namespace). Null value means this is a none mirrored (ordinary) namespace

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchApiV2NamespacesNamespaceResponse
            data of the updated direktiv namespace

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.namespaces.patches_a_direktiv_namespace(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patches_a_direktiv_namespace(
            namespace, mirror=mirror, request_options=request_options
        )
        return _response.data
