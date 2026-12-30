

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawSecretsClient, RawSecretsClient
from .types.get_api_v2namespaces_namespace_secrets_response import GetApiV2NamespacesNamespaceSecretsResponse
from .types.get_api_v2namespaces_namespace_secrets_secret_name_response import (
    GetApiV2NamespacesNamespaceSecretsSecretNameResponse,
)
from .types.patch_api_v2namespaces_namespace_secrets_secret_name_response import (
    PatchApiV2NamespacesNamespaceSecretsSecretNameResponse,
)
from .types.post_api_v2namespaces_namespace_secrets_response import PostApiV2NamespacesNamespaceSecretsResponse


OMIT = typing.cast(typing.Any, ...)


class SecretsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSecretsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSecretsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSecretsClient
        """
        return self._raw_client

    def gets_all_direktiv_secrets_in_a_namespace(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceSecretsResponse:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceSecretsResponse
            list of direktiv secrets

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.secrets.gets_all_direktiv_secrets_in_a_namespace(
            namespace="namespace",
        )
        """
        _response = self._raw_client.gets_all_direktiv_secrets_in_a_namespace(
            namespace, request_options=request_options
        )
        return _response.data

    def creates_a_new_direktiv_secret(
        self,
        namespace: str,
        *,
        name: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiV2NamespacesNamespaceSecretsResponse:
        """
        Parameters
        ----------
        namespace : str

        name : typing.Optional[str]
            a unique name string of the secret

        data : typing.Optional[str]
            base64 encoded string of the secret's data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV2NamespacesNamespaceSecretsResponse
            data of the created direktiv secret

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.secrets.creates_a_new_direktiv_secret(
            namespace="namespace",
        )
        """
        _response = self._raw_client.creates_a_new_direktiv_secret(
            namespace, name=name, data=data, request_options=request_options
        )
        return _response.data

    def fetches_a_direktiv_secret(
        self, namespace: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceSecretsSecretNameResponse:
        """
        Parameters
        ----------
        namespace : str

        secret_name : str
            name of the secret

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceSecretsSecretNameResponse
            data of the direktiv  secret

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.secrets.fetches_a_direktiv_secret(
            namespace="namespace",
            secret_name="secretName",
        )
        """
        _response = self._raw_client.fetches_a_direktiv_secret(namespace, secret_name, request_options=request_options)
        return _response.data

    def removes_a_direktiv_secret(
        self, namespace: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

        secret_name : str
            name of the secret

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.secrets.removes_a_direktiv_secret(
            namespace="namespace",
            secret_name="secretName",
        )
        """
        _response = self._raw_client.removes_a_direktiv_secret(namespace, secret_name, request_options=request_options)
        return _response.data

    def updates_a_direktiv_secret(
        self,
        namespace: str,
        secret_name: str,
        *,
        name: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchApiV2NamespacesNamespaceSecretsSecretNameResponse:
        """
        Parameters
        ----------
        namespace : str

        secret_name : str
            name of the secret

        name : typing.Optional[str]
            a unique name string of the secret

        data : typing.Optional[str]
            base64 encoded string of the secret's data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchApiV2NamespacesNamespaceSecretsSecretNameResponse
            data of the updated direktiv secret

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.secrets.updates_a_direktiv_secret(
            namespace="namespace",
            secret_name="secretName",
        )
        """
        _response = self._raw_client.updates_a_direktiv_secret(
            namespace, secret_name, name=name, data=data, request_options=request_options
        )
        return _response.data


class AsyncSecretsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSecretsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSecretsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSecretsClient
        """
        return self._raw_client

    async def gets_all_direktiv_secrets_in_a_namespace(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceSecretsResponse:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceSecretsResponse
            list of direktiv secrets

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.secrets.gets_all_direktiv_secrets_in_a_namespace(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.gets_all_direktiv_secrets_in_a_namespace(
            namespace, request_options=request_options
        )
        return _response.data

    async def creates_a_new_direktiv_secret(
        self,
        namespace: str,
        *,
        name: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiV2NamespacesNamespaceSecretsResponse:
        """
        Parameters
        ----------
        namespace : str

        name : typing.Optional[str]
            a unique name string of the secret

        data : typing.Optional[str]
            base64 encoded string of the secret's data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiV2NamespacesNamespaceSecretsResponse
            data of the created direktiv secret

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.secrets.creates_a_new_direktiv_secret(
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.creates_a_new_direktiv_secret(
            namespace, name=name, data=data, request_options=request_options
        )
        return _response.data

    async def fetches_a_direktiv_secret(
        self, namespace: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2NamespacesNamespaceSecretsSecretNameResponse:
        """
        Parameters
        ----------
        namespace : str

        secret_name : str
            name of the secret

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2NamespacesNamespaceSecretsSecretNameResponse
            data of the direktiv  secret

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.secrets.fetches_a_direktiv_secret(
                namespace="namespace",
                secret_name="secretName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.fetches_a_direktiv_secret(
            namespace, secret_name, request_options=request_options
        )
        return _response.data

    async def removes_a_direktiv_secret(
        self, namespace: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        namespace : str

        secret_name : str
            name of the secret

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
            await client.secrets.removes_a_direktiv_secret(
                namespace="namespace",
                secret_name="secretName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.removes_a_direktiv_secret(
            namespace, secret_name, request_options=request_options
        )
        return _response.data

    async def updates_a_direktiv_secret(
        self,
        namespace: str,
        secret_name: str,
        *,
        name: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchApiV2NamespacesNamespaceSecretsSecretNameResponse:
        """
        Parameters
        ----------
        namespace : str

        secret_name : str
            name of the secret

        name : typing.Optional[str]
            a unique name string of the secret

        data : typing.Optional[str]
            base64 encoded string of the secret's data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchApiV2NamespacesNamespaceSecretsSecretNameResponse
            data of the updated direktiv secret

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.secrets.updates_a_direktiv_secret(
                namespace="namespace",
                secret_name="secretName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updates_a_direktiv_secret(
            namespace, secret_name, name=name, data=data, request_options=request_options
        )
        return _response.data
