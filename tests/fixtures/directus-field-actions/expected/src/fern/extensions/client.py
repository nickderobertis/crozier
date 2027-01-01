

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawExtensionsClient, RawExtensionsClient
from .types.list_extensions_response import ListExtensionsResponse
from .types.update_extension_bundle_request_meta import UpdateExtensionBundleRequestMeta
from .types.update_extension_bundle_response import UpdateExtensionBundleResponse
from .types.update_extensions_request_meta import UpdateExtensionsRequestMeta
from .types.update_extensions_response import UpdateExtensionsResponse


OMIT = typing.cast(typing.Any, ...)


class ExtensionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExtensionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExtensionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExtensionsClient
        """
        return self._raw_client

    def list_extensions(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListExtensionsResponse:
        """
        List the installed extensions and their configuration in the project.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListExtensionsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.extensions.list_extensions()
        """
        _response = self._raw_client.list_extensions(request_options=request_options)
        return _response.data

    def update_extensions(
        self,
        name: str,
        *,
        meta: typing.Optional[UpdateExtensionsRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateExtensionsResponse:
        """
        Update an existing extension.

        Parameters
        ----------
        name : str

        meta : typing.Optional[UpdateExtensionsRequestMeta]
            Directus metadata for the extension. Where the configuration for the extension in the current project is stored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateExtensionsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.extensions.update_extensions(
            name="name",
        )
        """
        _response = self._raw_client.update_extensions(name, meta=meta, request_options=request_options)
        return _response.data

    def update_extension_bundle(
        self,
        bundle: str,
        name: str,
        *,
        meta: typing.Optional[UpdateExtensionBundleRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateExtensionBundleResponse:
        """
        Update an existing extension.

        Parameters
        ----------
        bundle : str

        name : str

        meta : typing.Optional[UpdateExtensionBundleRequestMeta]
            Directus metadata for the extension. Where the configuration for the extension in the current project is stored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateExtensionBundleResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.extensions.update_extension_bundle(
            bundle="bundle",
            name="name",
        )
        """
        _response = self._raw_client.update_extension_bundle(bundle, name, meta=meta, request_options=request_options)
        return _response.data


class AsyncExtensionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExtensionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExtensionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExtensionsClient
        """
        return self._raw_client

    async def list_extensions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListExtensionsResponse:
        """
        List the installed extensions and their configuration in the project.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListExtensionsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.extensions.list_extensions()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_extensions(request_options=request_options)
        return _response.data

    async def update_extensions(
        self,
        name: str,
        *,
        meta: typing.Optional[UpdateExtensionsRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateExtensionsResponse:
        """
        Update an existing extension.

        Parameters
        ----------
        name : str

        meta : typing.Optional[UpdateExtensionsRequestMeta]
            Directus metadata for the extension. Where the configuration for the extension in the current project is stored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateExtensionsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.extensions.update_extensions(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_extensions(name, meta=meta, request_options=request_options)
        return _response.data

    async def update_extension_bundle(
        self,
        bundle: str,
        name: str,
        *,
        meta: typing.Optional[UpdateExtensionBundleRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateExtensionBundleResponse:
        """
        Update an existing extension.

        Parameters
        ----------
        bundle : str

        name : str

        meta : typing.Optional[UpdateExtensionBundleRequestMeta]
            Directus metadata for the extension. Where the configuration for the extension in the current project is stored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateExtensionBundleResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.extensions.update_extension_bundle(
                bundle="bundle",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_extension_bundle(
            bundle, name, meta=meta, request_options=request_options
        )
        return _response.data
