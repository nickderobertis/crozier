

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.admin_provider_status import AdminProviderStatus
from ..types.admin_status import AdminStatus
from ..types.provider import Provider
from ..types.provider_key_status import ProviderKeyStatus
from ..types.provider_model_status import ProviderModelStatus
from ..types.sync_models_response import SyncModelsResponse
from .raw_client import AsyncRawAdminClient, RawAdminClient


OMIT = typing.cast(typing.Any, ...)


class AdminClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAdminClient
        """
        return self._raw_client

    def list_providers(self, *, request_options: typing.Optional[RequestOptions] = None) -> AdminStatus:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminStatus
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.admin.list_providers()
        """
        _response = self._raw_client.list_providers(request_options=request_options)
        return _response.data

    def set_key(
        self, provider: Provider, *, api_key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AdminProviderStatus:
        """
        Validate the key by listing models, then store it + cache the list atomically. A key the
        provider rejects → 400, and nothing is stored.

        Parameters
        ----------
        provider : Provider

        api_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminProviderStatus
            Successful Response

        Examples
        --------
        from fern import FernApi, Provider

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.admin.set_key(
            provider=Provider.ANTHROPIC,
            api_key="apiKey",
        )
        """
        _response = self._raw_client.set_key(provider, api_key=api_key, request_options=request_options)
        return _response.data

    def delete_key(
        self, provider: Provider, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderKeyStatus:
        """
        Parameters
        ----------
        provider : Provider

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderKeyStatus
            Successful Response

        Examples
        --------
        from fern import FernApi, Provider

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.admin.delete_key(
            provider=Provider.ANTHROPIC,
        )
        """
        _response = self._raw_client.delete_key(provider, request_options=request_options)
        return _response.data

    def set_tiers(
        self,
        provider: Provider,
        *,
        cheap: typing.Optional[str] = OMIT,
        fast: typing.Optional[str] = OMIT,
        strong: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProviderModelStatus:
        """
        Parameters
        ----------
        provider : Provider

        cheap : typing.Optional[str]

        fast : typing.Optional[str]

        strong : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderModelStatus
            Successful Response

        Examples
        --------
        from fern import FernApi, Provider

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.admin.set_tiers(
            provider=Provider.ANTHROPIC,
        )
        """
        _response = self._raw_client.set_tiers(
            provider, cheap=cheap, fast=fast, strong=strong, request_options=request_options
        )
        return _response.data

    def sync_models(
        self, provider: Provider, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SyncModelsResponse:
        """
        Parameters
        ----------
        provider : Provider

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncModelsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi, Provider

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.admin.sync_models(
            provider=Provider.ANTHROPIC,
        )
        """
        _response = self._raw_client.sync_models(provider, request_options=request_options)
        return _response.data


class AsyncAdminClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAdminClient
        """
        return self._raw_client

    async def list_providers(self, *, request_options: typing.Optional[RequestOptions] = None) -> AdminStatus:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminStatus
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.admin.list_providers()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_providers(request_options=request_options)
        return _response.data

    async def set_key(
        self, provider: Provider, *, api_key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AdminProviderStatus:
        """
        Validate the key by listing models, then store it + cache the list atomically. A key the
        provider rejects → 400, and nothing is stored.

        Parameters
        ----------
        provider : Provider

        api_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminProviderStatus
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Provider

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.admin.set_key(
                provider=Provider.ANTHROPIC,
                api_key="apiKey",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_key(provider, api_key=api_key, request_options=request_options)
        return _response.data

    async def delete_key(
        self, provider: Provider, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderKeyStatus:
        """
        Parameters
        ----------
        provider : Provider

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderKeyStatus
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Provider

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.admin.delete_key(
                provider=Provider.ANTHROPIC,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_key(provider, request_options=request_options)
        return _response.data

    async def set_tiers(
        self,
        provider: Provider,
        *,
        cheap: typing.Optional[str] = OMIT,
        fast: typing.Optional[str] = OMIT,
        strong: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProviderModelStatus:
        """
        Parameters
        ----------
        provider : Provider

        cheap : typing.Optional[str]

        fast : typing.Optional[str]

        strong : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderModelStatus
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Provider

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.admin.set_tiers(
                provider=Provider.ANTHROPIC,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_tiers(
            provider, cheap=cheap, fast=fast, strong=strong, request_options=request_options
        )
        return _response.data

    async def sync_models(
        self, provider: Provider, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SyncModelsResponse:
        """
        Parameters
        ----------
        provider : Provider

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncModelsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Provider

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.admin.sync_models(
                provider=Provider.ANTHROPIC,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sync_models(provider, request_options=request_options)
        return _response.data
