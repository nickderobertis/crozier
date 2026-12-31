

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAiClient, RawAiClient
from .types.get_api_ai_debug_log_response import GetApiAiDebugLogResponse
from .types.post_api_ai_models_request_provider import PostApiAiModelsRequestProvider
from .types.post_api_ai_models_response import PostApiAiModelsResponse
from .types.post_api_ai_test_request_provider import PostApiAiTestRequestProvider
from .types.post_api_ai_test_response import PostApiAiTestResponse


OMIT = typing.cast(typing.Any, ...)


class AiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAiClient
        """
        return self._raw_client

    def test_an_ai_provider_configuration(
        self,
        *,
        provider: PostApiAiTestRequestProvider,
        base_url: typing.Optional[str] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiAiTestResponse:
        """
        Parameters
        ----------
        provider : PostApiAiTestRequestProvider

        base_url : typing.Optional[str]

        api_key : typing.Optional[str]

        model : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiAiTestResponse
            Test result.

        Examples
        --------
        from fern.ai import PostApiAiTestRequestProvider

        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.ai.test_an_ai_provider_configuration(
            provider=PostApiAiTestRequestProvider.OPENAI,
        )
        """
        _response = self._raw_client.test_an_ai_provider_configuration(
            provider=provider, base_url=base_url, api_key=api_key, model=model, request_options=request_options
        )
        return _response.data

    def fetch_available_models_from_a_provider(
        self,
        *,
        provider: PostApiAiModelsRequestProvider,
        base_url: typing.Optional[str] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiAiModelsResponse:
        """
        Parameters
        ----------
        provider : PostApiAiModelsRequestProvider

        base_url : typing.Optional[str]

        api_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiAiModelsResponse
            Available models.

        Examples
        --------
        from fern.ai import PostApiAiModelsRequestProvider

        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.ai.fetch_available_models_from_a_provider(
            provider=PostApiAiModelsRequestProvider.OPENAI,
        )
        """
        _response = self._raw_client.fetch_available_models_from_a_provider(
            provider=provider, base_url=base_url, api_key=api_key, request_options=request_options
        )
        return _response.data

    def read_ai_debug_log_entries(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiAiDebugLogResponse:
        """
        This read requires the admin token whenever `AUDITOR_ADMIN_TOKEN` is
        set OR the instance is network-exposed. `/api/ai/debug-log` is one of
        the proxy's gated read prefixes, and this handler additionally checks
        `adminTokenConfigured() || isNetworkExposed()` — so a loopback-only
        install with a token configured still gets a 401.

        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiAiDebugLogResponse
            Debug log rows newest first.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.ai.read_ai_debug_log_entries()
        """
        _response = self._raw_client.read_ai_debug_log_entries(limit=limit, request_options=request_options)
        return _response.data

    def clear_the_ai_debug_log(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.ai.clear_the_ai_debug_log()
        """
        _response = self._raw_client.clear_the_ai_debug_log(request_options=request_options)
        return _response.data


class AsyncAiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAiClient
        """
        return self._raw_client

    async def test_an_ai_provider_configuration(
        self,
        *,
        provider: PostApiAiTestRequestProvider,
        base_url: typing.Optional[str] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiAiTestResponse:
        """
        Parameters
        ----------
        provider : PostApiAiTestRequestProvider

        base_url : typing.Optional[str]

        api_key : typing.Optional[str]

        model : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiAiTestResponse
            Test result.

        Examples
        --------
        import asyncio

        from fern.ai import PostApiAiTestRequestProvider

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.ai.test_an_ai_provider_configuration(
                provider=PostApiAiTestRequestProvider.OPENAI,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.test_an_ai_provider_configuration(
            provider=provider, base_url=base_url, api_key=api_key, model=model, request_options=request_options
        )
        return _response.data

    async def fetch_available_models_from_a_provider(
        self,
        *,
        provider: PostApiAiModelsRequestProvider,
        base_url: typing.Optional[str] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiAiModelsResponse:
        """
        Parameters
        ----------
        provider : PostApiAiModelsRequestProvider

        base_url : typing.Optional[str]

        api_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiAiModelsResponse
            Available models.

        Examples
        --------
        import asyncio

        from fern.ai import PostApiAiModelsRequestProvider

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.ai.fetch_available_models_from_a_provider(
                provider=PostApiAiModelsRequestProvider.OPENAI,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.fetch_available_models_from_a_provider(
            provider=provider, base_url=base_url, api_key=api_key, request_options=request_options
        )
        return _response.data

    async def read_ai_debug_log_entries(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiAiDebugLogResponse:
        """
        This read requires the admin token whenever `AUDITOR_ADMIN_TOKEN` is
        set OR the instance is network-exposed. `/api/ai/debug-log` is one of
        the proxy's gated read prefixes, and this handler additionally checks
        `adminTokenConfigured() || isNetworkExposed()` — so a loopback-only
        install with a token configured still gets a 401.

        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiAiDebugLogResponse
            Debug log rows newest first.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.ai.read_ai_debug_log_entries()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_ai_debug_log_entries(limit=limit, request_options=request_options)
        return _response.data

    async def clear_the_ai_debug_log(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.ai.clear_the_ai_debug_log()


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_the_ai_debug_log(request_options=request_options)
        return _response.data
