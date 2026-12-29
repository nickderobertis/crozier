

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ai_gateway_chat_gpt_login_response import AiGatewayChatGptLoginResponse
from ..types.ai_gateway_provider_kind_list_response import AiGatewayProviderKindListResponse
from ..types.ai_gateway_provider_list_response import AiGatewayProviderListResponse
from ..types.ai_gateway_provider_response import AiGatewayProviderResponse
from .raw_client import AsyncRawAiGatewayClient, RawAiGatewayClient
from .types.ai_gateway_credential_strategy_write_request_strategy import AiGatewayCredentialStrategyWriteRequestStrategy


OMIT = typing.cast(typing.Any, ...)


class AiGatewayClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAiGatewayClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAiGatewayClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAiGatewayClient
        """
        return self._raw_client

    def ankole_web_ai_gateway_provider_controller_put_credential(
        self,
        provider_id: str,
        credential_id: str,
        *,
        disabled_at: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        credential_id : str


        disabled_at : typing.Optional[str]

        id : typing.Optional[str]

        label : typing.Optional[str]

        priority : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_provider_controller_put_credential(
            provider_id="provider_id",
            credential_id="credential_id",
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_provider_controller_put_credential(
            provider_id,
            credential_id,
            disabled_at=disabled_at,
            id=id,
            label=label,
            priority=priority,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_ai_gateway_provider_controller_delete_credential(
        self, provider_id: str, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        credential_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_provider_controller_delete_credential(
            provider_id="provider_id",
            credential_id="credential_id",
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_provider_controller_delete_credential(
            provider_id, credential_id, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_provider_controller_add_credential(
        self,
        provider_id: str,
        *,
        disabled_at: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        disabled_at : typing.Optional[str]

        id : typing.Optional[str]

        label : typing.Optional[str]

        priority : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_provider_controller_add_credential(
            provider_id="provider_id",
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_provider_controller_add_credential(
            provider_id, disabled_at=disabled_at, id=id, label=label, priority=priority, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_controller_responses(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            OpenResponses response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_controller_responses(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_controller_responses(
            request=request, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_provider_controller_provider_kinds(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiGatewayProviderKindListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderKindListResponse
            Provider kinds

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_provider_controller_provider_kinds()
        """
        _response = self._raw_client.ankole_web_ai_gateway_provider_controller_provider_kinds(
            request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_provider_controller_put_credential_strategy(
        self,
        provider_id: str,
        *,
        strategy: AiGatewayCredentialStrategyWriteRequestStrategy,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        strategy : AiGatewayCredentialStrategyWriteRequestStrategy

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        from fern.ai_gateway import AiGatewayCredentialStrategyWriteRequestStrategy

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_provider_controller_put_credential_strategy(
            provider_id="provider_id",
            strategy=AiGatewayCredentialStrategyWriteRequestStrategy.FILL_FIRST,
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_provider_controller_put_credential_strategy(
            provider_id, strategy=strategy, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_provider_controller_show(
        self, provider_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_provider_controller_show(
            provider_id="provider_id",
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_provider_controller_show(
            provider_id, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_provider_controller_put_provider(
        self,
        provider_id_path_param: str,
        *,
        base_url: typing.Optional[str] = OMIT,
        connection_options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credential_pool: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        provider_id: typing.Optional[str] = OMIT,
        provider_kind: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id_path_param : str


        base_url : typing.Optional[str]

        connection_options : typing.Optional[typing.Dict[str, typing.Any]]

        credential_pool : typing.Optional[typing.Dict[str, typing.Any]]

        provider_id : typing.Optional[str]

        provider_kind : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_provider_controller_put_provider(
            provider_id_path_param="provider_id",
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_provider_controller_put_provider(
            provider_id_path_param,
            base_url=base_url,
            connection_options=connection_options,
            credential_pool=credential_pool,
            provider_id=provider_id,
            provider_kind=provider_kind,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_ai_gateway_provider_controller_delete_provider(
        self, provider_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_provider_controller_delete_provider(
            provider_id="provider_id",
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_provider_controller_delete_provider(
            provider_id, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_controller_models(
        self,
        *,
        output_modalities: typing.Optional[str] = None,
        input_modalities: typing.Optional[str] = None,
        supported_parameters: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        context: typing.Optional[int] = None,
        min_price: typing.Optional[float] = None,
        max_price: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        output_modalities : typing.Optional[str]
            Comma-separated output modalities or all

        input_modalities : typing.Optional[str]
            Comma-separated input modalities

        supported_parameters : typing.Optional[str]
            Comma-separated supported request parameters

        sort : typing.Optional[str]
            OpenRouter-style sort key

        q : typing.Optional[str]
            Free-text selector search

        context : typing.Optional[int]
            Minimum context length

        min_price : typing.Optional[float]
            Minimum prompt price

        max_price : typing.Optional[float]
            Maximum prompt price

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            OpenRouter-style model list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_controller_models()
        """
        _response = self._raw_client.ankole_web_ai_gateway_controller_models(
            output_modalities=output_modalities,
            input_modalities=input_modalities,
            supported_parameters=supported_parameters,
            sort=sort,
            q=q,
            context=context,
            min_price=min_price,
            max_price=max_price,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_ai_gateway_controller_web_fetch(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Web fetch response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_controller_web_fetch(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_controller_web_fetch(
            request=request, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_controller_retrieve_response(
        self, response_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        response_id : str
            Stored response id, formatted as resp_{uuid}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            OpenResponses response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_controller_retrieve_response(
            response_id="response_id",
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_controller_retrieve_response(
            response_id, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_provider_controller_complete_chatgpt_browser_login(
        self,
        provider_id: str,
        *,
        callback_url: str,
        login_context: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayChatGptLoginResponse:
        """
        Parameters
        ----------
        provider_id : str


        callback_url : str

        login_context : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayChatGptLoginResponse
            ChatGPT login

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_provider_controller_complete_chatgpt_browser_login(
            provider_id="provider_id",
            callback_url="callback_url",
            login_context={"key": "value"},
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_provider_controller_complete_chatgpt_browser_login(
            provider_id, callback_url=callback_url, login_context=login_context, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_provider_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiGatewayProviderListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderListResponse
            AIGateway providers

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_provider_controller_index()
        """
        _response = self._raw_client.ankole_web_ai_gateway_provider_controller_index(request_options=request_options)
        return _response.data

    def ankole_web_ai_gateway_controller_web_search(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Web search response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_controller_web_search(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_controller_web_search(
            request=request, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_provider_controller_add_chatgpt_enterprise_credential(
        self,
        provider_id: str,
        *,
        access_token: str,
        account_id: str,
        email: typing.Optional[str] = OMIT,
        fedramp: typing.Optional[bool] = OMIT,
        id: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        plan_type: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        access_token : str

        account_id : str

        email : typing.Optional[str]

        fedramp : typing.Optional[bool]

        id : typing.Optional[str]

        label : typing.Optional[str]

        plan_type : typing.Optional[str]

        priority : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_provider_controller_add_chatgpt_enterprise_credential(
            provider_id="provider_id",
            access_token="access_token",
            account_id="account_id",
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_provider_controller_add_chatgpt_enterprise_credential(
            provider_id,
            access_token=access_token,
            account_id=account_id,
            email=email,
            fedramp=fedramp,
            id=id,
            label=label,
            plan_type=plan_type,
            priority=priority,
            request_options=request_options,
        )
        return _response.data

    def ankole_web_ai_gateway_provider_controller_poll_chatgpt_login(
        self,
        provider_id: str,
        *,
        login_context: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayChatGptLoginResponse:
        """
        Parameters
        ----------
        provider_id : str


        login_context : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayChatGptLoginResponse
            ChatGPT login

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_provider_controller_poll_chatgpt_login(
            provider_id="provider_id",
            login_context={"key": "value"},
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_provider_controller_poll_chatgpt_login(
            provider_id, login_context=login_context, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_controller_rerank(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Rerank response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_controller_rerank(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_controller_rerank(
            request=request, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_controller_embeddings(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Embedding response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_controller_embeddings(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_controller_embeddings(
            request=request, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_provider_controller_start_chatgpt_login(
        self,
        provider_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayChatGptLoginResponse:
        """
        Parameters
        ----------
        provider_id : str


        id : typing.Optional[str]

        label : typing.Optional[str]

        priority : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayChatGptLoginResponse
            ChatGPT login

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_provider_controller_start_chatgpt_login(
            provider_id="provider_id",
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_provider_controller_start_chatgpt_login(
            provider_id, id=id, label=label, priority=priority, request_options=request_options
        )
        return _response.data

    def ankole_web_ai_gateway_provider_controller_enable_provider(
        self, provider_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.ai_gateway.ankole_web_ai_gateway_provider_controller_enable_provider(
            provider_id="provider_id",
        )
        """
        _response = self._raw_client.ankole_web_ai_gateway_provider_controller_enable_provider(
            provider_id, request_options=request_options
        )
        return _response.data


class AsyncAiGatewayClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAiGatewayClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAiGatewayClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAiGatewayClient
        """
        return self._raw_client

    async def ankole_web_ai_gateway_provider_controller_put_credential(
        self,
        provider_id: str,
        credential_id: str,
        *,
        disabled_at: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        credential_id : str


        disabled_at : typing.Optional[str]

        id : typing.Optional[str]

        label : typing.Optional[str]

        priority : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_provider_controller_put_credential(
                provider_id="provider_id",
                credential_id="credential_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_provider_controller_put_credential(
            provider_id,
            credential_id,
            disabled_at=disabled_at,
            id=id,
            label=label,
            priority=priority,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_ai_gateway_provider_controller_delete_credential(
        self, provider_id: str, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        credential_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_provider_controller_delete_credential(
                provider_id="provider_id",
                credential_id="credential_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_provider_controller_delete_credential(
            provider_id, credential_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_provider_controller_add_credential(
        self,
        provider_id: str,
        *,
        disabled_at: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        disabled_at : typing.Optional[str]

        id : typing.Optional[str]

        label : typing.Optional[str]

        priority : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_provider_controller_add_credential(
                provider_id="provider_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_provider_controller_add_credential(
            provider_id, disabled_at=disabled_at, id=id, label=label, priority=priority, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_controller_responses(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            OpenResponses response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_controller_responses(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_controller_responses(
            request=request, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_provider_controller_provider_kinds(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiGatewayProviderKindListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderKindListResponse
            Provider kinds

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_provider_controller_provider_kinds()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_provider_controller_provider_kinds(
            request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_provider_controller_put_credential_strategy(
        self,
        provider_id: str,
        *,
        strategy: AiGatewayCredentialStrategyWriteRequestStrategy,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        strategy : AiGatewayCredentialStrategyWriteRequestStrategy

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        import asyncio

        from fern.ai_gateway import AiGatewayCredentialStrategyWriteRequestStrategy

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_provider_controller_put_credential_strategy(
                provider_id="provider_id",
                strategy=AiGatewayCredentialStrategyWriteRequestStrategy.FILL_FIRST,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_provider_controller_put_credential_strategy(
            provider_id, strategy=strategy, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_provider_controller_show(
        self, provider_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_provider_controller_show(
                provider_id="provider_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_provider_controller_show(
            provider_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_provider_controller_put_provider(
        self,
        provider_id_path_param: str,
        *,
        base_url: typing.Optional[str] = OMIT,
        connection_options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credential_pool: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        provider_id: typing.Optional[str] = OMIT,
        provider_kind: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id_path_param : str


        base_url : typing.Optional[str]

        connection_options : typing.Optional[typing.Dict[str, typing.Any]]

        credential_pool : typing.Optional[typing.Dict[str, typing.Any]]

        provider_id : typing.Optional[str]

        provider_kind : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_provider_controller_put_provider(
                provider_id_path_param="provider_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_provider_controller_put_provider(
            provider_id_path_param,
            base_url=base_url,
            connection_options=connection_options,
            credential_pool=credential_pool,
            provider_id=provider_id,
            provider_kind=provider_kind,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_ai_gateway_provider_controller_delete_provider(
        self, provider_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_provider_controller_delete_provider(
                provider_id="provider_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_provider_controller_delete_provider(
            provider_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_controller_models(
        self,
        *,
        output_modalities: typing.Optional[str] = None,
        input_modalities: typing.Optional[str] = None,
        supported_parameters: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        context: typing.Optional[int] = None,
        min_price: typing.Optional[float] = None,
        max_price: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        output_modalities : typing.Optional[str]
            Comma-separated output modalities or all

        input_modalities : typing.Optional[str]
            Comma-separated input modalities

        supported_parameters : typing.Optional[str]
            Comma-separated supported request parameters

        sort : typing.Optional[str]
            OpenRouter-style sort key

        q : typing.Optional[str]
            Free-text selector search

        context : typing.Optional[int]
            Minimum context length

        min_price : typing.Optional[float]
            Minimum prompt price

        max_price : typing.Optional[float]
            Maximum prompt price

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            OpenRouter-style model list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_controller_models()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_controller_models(
            output_modalities=output_modalities,
            input_modalities=input_modalities,
            supported_parameters=supported_parameters,
            sort=sort,
            q=q,
            context=context,
            min_price=min_price,
            max_price=max_price,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_ai_gateway_controller_web_fetch(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Web fetch response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_controller_web_fetch(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_controller_web_fetch(
            request=request, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_controller_retrieve_response(
        self, response_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        response_id : str
            Stored response id, formatted as resp_{uuid}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            OpenResponses response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_controller_retrieve_response(
                response_id="response_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_controller_retrieve_response(
            response_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_provider_controller_complete_chatgpt_browser_login(
        self,
        provider_id: str,
        *,
        callback_url: str,
        login_context: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayChatGptLoginResponse:
        """
        Parameters
        ----------
        provider_id : str


        callback_url : str

        login_context : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayChatGptLoginResponse
            ChatGPT login

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_provider_controller_complete_chatgpt_browser_login(
                provider_id="provider_id",
                callback_url="callback_url",
                login_context={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_provider_controller_complete_chatgpt_browser_login(
            provider_id, callback_url=callback_url, login_context=login_context, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_provider_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiGatewayProviderListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderListResponse
            AIGateway providers

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_provider_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_provider_controller_index(
            request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_controller_web_search(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Web search response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_controller_web_search(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_controller_web_search(
            request=request, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_provider_controller_add_chatgpt_enterprise_credential(
        self,
        provider_id: str,
        *,
        access_token: str,
        account_id: str,
        email: typing.Optional[str] = OMIT,
        fedramp: typing.Optional[bool] = OMIT,
        id: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        plan_type: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        access_token : str

        account_id : str

        email : typing.Optional[str]

        fedramp : typing.Optional[bool]

        id : typing.Optional[str]

        label : typing.Optional[str]

        plan_type : typing.Optional[str]

        priority : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_provider_controller_add_chatgpt_enterprise_credential(
                provider_id="provider_id",
                access_token="access_token",
                account_id="account_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_provider_controller_add_chatgpt_enterprise_credential(
            provider_id,
            access_token=access_token,
            account_id=account_id,
            email=email,
            fedramp=fedramp,
            id=id,
            label=label,
            plan_type=plan_type,
            priority=priority,
            request_options=request_options,
        )
        return _response.data

    async def ankole_web_ai_gateway_provider_controller_poll_chatgpt_login(
        self,
        provider_id: str,
        *,
        login_context: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayChatGptLoginResponse:
        """
        Parameters
        ----------
        provider_id : str


        login_context : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayChatGptLoginResponse
            ChatGPT login

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_provider_controller_poll_chatgpt_login(
                provider_id="provider_id",
                login_context={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_provider_controller_poll_chatgpt_login(
            provider_id, login_context=login_context, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_controller_rerank(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Rerank response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_controller_rerank(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_controller_rerank(
            request=request, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_controller_embeddings(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Embedding response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_controller_embeddings(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_controller_embeddings(
            request=request, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_provider_controller_start_chatgpt_login(
        self,
        provider_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        label: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AiGatewayChatGptLoginResponse:
        """
        Parameters
        ----------
        provider_id : str


        id : typing.Optional[str]

        label : typing.Optional[str]

        priority : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayChatGptLoginResponse
            ChatGPT login

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_provider_controller_start_chatgpt_login(
                provider_id="provider_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_provider_controller_start_chatgpt_login(
            provider_id, id=id, label=label, priority=priority, request_options=request_options
        )
        return _response.data

    async def ankole_web_ai_gateway_provider_controller_enable_provider(
        self, provider_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AiGatewayProviderResponse:
        """
        Parameters
        ----------
        provider_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiGatewayProviderResponse
            AIGateway provider

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ai_gateway.ankole_web_ai_gateway_provider_controller_enable_provider(
                provider_id="provider_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_ai_gateway_provider_controller_enable_provider(
            provider_id, request_options=request_options
        )
        return _response.data
