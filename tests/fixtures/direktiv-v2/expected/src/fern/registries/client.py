

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawRegistriesClient, RawRegistriesClient
from .types.get_api_v2namespaces_namespace_registries_response import GetApiV2NamespacesNamespaceRegistriesResponse
from .types.post_api_v2namespaces_namespace_registries_response import PostApiV2NamespacesNamespaceRegistriesResponse


OMIT = typing.cast(typing.Any, ...)


class RegistriesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRegistriesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRegistriesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRegistriesClient
        """
        return self._raw_client

    def get_all_namespace_registries(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceRegistriesResponse:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceRegistriesResponse
            Registries list returned

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.registries.get_all_namespace_registries(
            namespace="namespace",
        )
        """
        _response = self._raw_client.get_all_namespace_registries(namespace, request_options=request_options)
        return _response.data

    def create_a_new_registry_secret(
        self,
        namespace: str,
        *,
        url: typing.Optional[str] = OMIT,
        user: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiV2NamespacesNamespaceRegistriesResponse:
        """
        Parameters
        ----------
        namespace : str

        url : typing.Optional[str]
            url of the registry

        user : typing.Optional[str]
            username of the registry

        password : typing.Optional[str]
            password string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV2NamespacesNamespaceRegistriesResponse
            Created registry object returned

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.registries.create_a_new_registry_secret(
            namespace="namespace",
        )
        """
        _response = self._raw_client.create_a_new_registry_secret(
            namespace, url=url, user=user, password=password, request_options=request_options
        )
        return _response.data

    def remove_a_registry_secret(
        self, namespace: str, registry_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

        registry_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.registries.remove_a_registry_secret(
            namespace="namespace",
            registry_id="registryID",
        )
        """
        _response = self._raw_client.remove_a_registry_secret(namespace, registry_id, request_options=request_options)
        return _response.data


class AsyncRegistriesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRegistriesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRegistriesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRegistriesClient
        """
        return self._raw_client

    async def get_all_namespace_registries(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceRegistriesResponse:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceRegistriesResponse
            Registries list returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.registries.get_all_namespace_registries(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_namespace_registries(namespace, request_options=request_options)
        return _response.data

    async def create_a_new_registry_secret(
        self,
        namespace: str,
        *,
        url: typing.Optional[str] = OMIT,
        user: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiV2NamespacesNamespaceRegistriesResponse:
        """
        Parameters
        ----------
        namespace : str

        url : typing.Optional[str]
            url of the registry

        user : typing.Optional[str]
            username of the registry

        password : typing.Optional[str]
            password string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV2NamespacesNamespaceRegistriesResponse
            Created registry object returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.registries.create_a_new_registry_secret(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_new_registry_secret(
            namespace, url=url, user=user, password=password, request_options=request_options
        )
        return _response.data

    async def remove_a_registry_secret(
        self, namespace: str, registry_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

        registry_id : str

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
            await client.registries.remove_a_registry_secret(
                namespace="namespace",
                registry_id="registryID",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_a_registry_secret(
            namespace, registry_id, request_options=request_options
        )
        return _response.data
