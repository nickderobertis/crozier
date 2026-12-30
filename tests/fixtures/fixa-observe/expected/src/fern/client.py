

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.delete_evaluations_groups_id_response import DeleteEvaluationsGroupsIdResponse
from .types.evaluation import Evaluation
from .types.evaluation_group import EvaluationGroup
from .types.evaluation_template import EvaluationTemplate

if typing.TYPE_CHECKING:
    from .alerts.client import AlertsClient, AsyncAlertsClient
    from .calls.client import AsyncCallsClient, CallsClient
    from .searches.client import AsyncSearchesClient, SearchesClient

OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    token : typing.Union[str, typing.Callable[[], str]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.Client]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import FernApi

    client = FernApi(
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        token: typing.Union[str, typing.Callable[[], str]],
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = SyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            token=token,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else httpx.Client(timeout=_defaulted_timeout, follow_redirects=follow_redirects)
            if follow_redirects is not None
            else httpx.Client(timeout=_defaulted_timeout),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)
        self._calls: typing.Optional[CallsClient] = None
        self._searches: typing.Optional[SearchesClient] = None
        self._alerts: typing.Optional[AlertsClient] = None

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def get_evaluations_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EvaluationTemplate]:
        """
        Get evaluation templates

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EvaluationTemplate]
            Evaluation templates retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.get_evaluations_templates()
        """
        _response = self._raw_client.get_evaluations_templates(request_options=request_options)
        return _response.data

    def post_evaluations_templates(
        self,
        *,
        name: str,
        description: str,
        params: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EvaluationTemplate:
        """
        Create evaluation template

        Parameters
        ----------
        name : str
            Name of the evaluation template input

        description : str
            Description of the evaluation template input

        params : typing.Optional[typing.Sequence[str]]
            Parameters for the evaluation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationTemplate
            Template created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.post_evaluations_templates(
            name="name",
            description="description",
        )
        """
        _response = self._raw_client.post_evaluations_templates(
            name=name, description=description, params=params, request_options=request_options
        )
        return _response.data

    def get_evaluations_templates_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EvaluationTemplate:
        """
        get evaluation template

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationTemplate
            evaluation template retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.get_evaluations_templates_id(
            id="id",
        )
        """
        _response = self._raw_client.get_evaluations_templates_id(id, request_options=request_options)
        return _response.data

    def put_evaluations_templates_id(
        self,
        id: str,
        *,
        name: str,
        description: str,
        params: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EvaluationTemplate:
        """
        update evaluation template

        Parameters
        ----------
        id : str

        name : str
            Name of the evaluation template input

        description : str
            Description of the evaluation template input

        params : typing.Optional[typing.Sequence[str]]
            Parameters for the evaluation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationTemplate
            Template updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.put_evaluations_templates_id(
            id="id",
            name="name",
            description="description",
        )
        """
        _response = self._raw_client.put_evaluations_templates_id(
            id, name=name, description=description, params=params, request_options=request_options
        )
        return _response.data

    def delete_evaluations_templates_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EvaluationTemplate:
        """
        delete evaluation template

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationTemplate
            Template deleted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.delete_evaluations_templates_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_evaluations_templates_id(id, request_options=request_options)
        return _response.data

    def get_evaluations(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Evaluation]:
        """
        get evaluations

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Evaluation]
            evaluations retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.get_evaluations()
        """
        _response = self._raw_client.get_evaluations(request_options=request_options)
        return _response.data

    def post_evaluations(
        self,
        *,
        evaluation_template_id: str,
        enabled: typing.Optional[bool] = OMIT,
        is_critical: typing.Optional[bool] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        scenario_id: typing.Optional[str] = OMIT,
        evaluation_group_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Evaluation:
        """
        Create evaluation

        Parameters
        ----------
        evaluation_template_id : str
            ID of the associated evaluation template

        enabled : typing.Optional[bool]
            Whether the evaluation is enabled

        is_critical : typing.Optional[bool]
            Whether this is a critical evaluation

        params : typing.Optional[typing.Dict[str, typing.Any]]
            JSON parameters for the evaluation

        scenario_id : typing.Optional[str]
            Optional ID of the associated scenario

        evaluation_group_id : typing.Optional[str]
            Optional ID of the associated evaluation group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Evaluation
            Evaluation created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.post_evaluations(
            evaluation_template_id="evaluationTemplateId",
        )
        """
        _response = self._raw_client.post_evaluations(
            evaluation_template_id=evaluation_template_id,
            enabled=enabled,
            is_critical=is_critical,
            params=params,
            scenario_id=scenario_id,
            evaluation_group_id=evaluation_group_id,
            request_options=request_options,
        )
        return _response.data

    def get_evaluations_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Evaluation:
        """
        get evaluation

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Evaluation
            evaluation retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.get_evaluations_id(
            id="id",
        )
        """
        _response = self._raw_client.get_evaluations_id(id, request_options=request_options)
        return _response.data

    def put_evaluations_id(
        self,
        id: str,
        *,
        evaluation_template_id: str,
        enabled: typing.Optional[bool] = OMIT,
        is_critical: typing.Optional[bool] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        scenario_id: typing.Optional[str] = OMIT,
        evaluation_group_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Evaluation:
        """
        Update evaluation

        Parameters
        ----------
        id : str

        evaluation_template_id : str
            ID of the associated evaluation template

        enabled : typing.Optional[bool]
            Whether the evaluation is enabled

        is_critical : typing.Optional[bool]
            Whether this is a critical evaluation

        params : typing.Optional[typing.Dict[str, typing.Any]]
            JSON parameters for the evaluation

        scenario_id : typing.Optional[str]
            Optional ID of the associated scenario

        evaluation_group_id : typing.Optional[str]
            Optional ID of the associated evaluation group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Evaluation
            Evaluation updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.put_evaluations_id(
            id="id",
            evaluation_template_id="evaluationTemplateId",
        )
        """
        _response = self._raw_client.put_evaluations_id(
            id,
            evaluation_template_id=evaluation_template_id,
            enabled=enabled,
            is_critical=is_critical,
            params=params,
            scenario_id=scenario_id,
            evaluation_group_id=evaluation_group_id,
            request_options=request_options,
        )
        return _response.data

    def delete_evaluations_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Evaluation:
        """
        Delete evaluation

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Evaluation
            Evaluation deleted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.delete_evaluations_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_evaluations_id(id, request_options=request_options)
        return _response.data

    def get_evaluations_groups(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EvaluationGroup]:
        """
        Get evaluation groups

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EvaluationGroup]
            Evaluation groups retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.get_evaluations_groups()
        """
        _response = self._raw_client.get_evaluations_groups(request_options=request_options)
        return _response.data

    def post_evaluations_groups(
        self, *, name: str, evaluation_group_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> EvaluationGroup:
        """
        Create evaluation group

        Parameters
        ----------
        name : str
            Name of the evaluation group input

        evaluation_group_id : str
            ID of the associated evaluation group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationGroup
            Group created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.post_evaluations_groups(
            name="name",
            evaluation_group_id="evaluationGroupId",
        )
        """
        _response = self._raw_client.post_evaluations_groups(
            name=name, evaluation_group_id=evaluation_group_id, request_options=request_options
        )
        return _response.data

    def get_evaluations_groups_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EvaluationGroup:
        """
        Get evaluation group

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationGroup
            Evaluation group retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.get_evaluations_groups_id(
            id="id",
        )
        """
        _response = self._raw_client.get_evaluations_groups_id(id, request_options=request_options)
        return _response.data

    def put_evaluations_groups_id(
        self, id: str, *, name: str, evaluation_group_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> EvaluationGroup:
        """
        Update evaluation group

        Parameters
        ----------
        id : str

        name : str
            Name of the evaluation group input

        evaluation_group_id : str
            ID of the associated evaluation group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationGroup
            Group updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.put_evaluations_groups_id(
            id="id",
            name="name",
            evaluation_group_id="evaluationGroupId",
        )
        """
        _response = self._raw_client.put_evaluations_groups_id(
            id, name=name, evaluation_group_id=evaluation_group_id, request_options=request_options
        )
        return _response.data

    def delete_evaluations_groups_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteEvaluationsGroupsIdResponse:
        """
        Delete evaluation group

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteEvaluationsGroupsIdResponse
            Group deleted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.delete_evaluations_groups_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_evaluations_groups_id(id, request_options=request_options)
        return _response.data

    @property
    def calls(self):
        if self._calls is None:
            from .calls.client import CallsClient

            self._calls = CallsClient(client_wrapper=self._client_wrapper)
        return self._calls

    @property
    def searches(self):
        if self._searches is None:
            from .searches.client import SearchesClient

            self._searches = SearchesClient(client_wrapper=self._client_wrapper)
        return self._searches

    @property
    def alerts(self):
        if self._alerts is None:
            from .alerts.client import AlertsClient

            self._alerts = AlertsClient(client_wrapper=self._client_wrapper)
        return self._alerts


def _make_default_async_client(
    timeout: typing.Optional[float],
    follow_redirects: typing.Optional[bool],
) -> httpx.AsyncClient:
    try:
        import httpx_aiohttp
    except ImportError:
        pass
    else:
        if follow_redirects is not None:
            return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout, follow_redirects=follow_redirects)
        return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout)

    if follow_redirects is not None:
        return httpx.AsyncClient(timeout=timeout, follow_redirects=follow_redirects)
    return httpx.AsyncClient(timeout=timeout)


class AsyncFernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    token : typing.Union[str, typing.Callable[[], str]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    async_token : typing.Optional[typing.Callable[[], typing.Awaitable[str]]]
        An async callable that returns a bearer token. Use this when token acquisition involves async I/O (e.g., refreshing tokens via an async HTTP client). When provided, this is used instead of the synchronous token for async requests.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi(
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        token: typing.Union[str, typing.Callable[[], str]],
        headers: typing.Optional[typing.Dict[str, str]] = None,
        async_token: typing.Optional[typing.Callable[[], typing.Awaitable[str]]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = AsyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            token=token,
            headers=headers,
            async_token=async_token,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)
        self._calls: typing.Optional[AsyncCallsClient] = None
        self._searches: typing.Optional[AsyncSearchesClient] = None
        self._alerts: typing.Optional[AsyncAlertsClient] = None

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def get_evaluations_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EvaluationTemplate]:
        """
        Get evaluation templates

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EvaluationTemplate]
            Evaluation templates retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.get_evaluations_templates()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_evaluations_templates(request_options=request_options)
        return _response.data

    async def post_evaluations_templates(
        self,
        *,
        name: str,
        description: str,
        params: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EvaluationTemplate:
        """
        Create evaluation template

        Parameters
        ----------
        name : str
            Name of the evaluation template input

        description : str
            Description of the evaluation template input

        params : typing.Optional[typing.Sequence[str]]
            Parameters for the evaluation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationTemplate
            Template created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.post_evaluations_templates(
                name="name",
                description="description",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_evaluations_templates(
            name=name, description=description, params=params, request_options=request_options
        )
        return _response.data

    async def get_evaluations_templates_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EvaluationTemplate:
        """
        get evaluation template

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationTemplate
            evaluation template retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.get_evaluations_templates_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_evaluations_templates_id(id, request_options=request_options)
        return _response.data

    async def put_evaluations_templates_id(
        self,
        id: str,
        *,
        name: str,
        description: str,
        params: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EvaluationTemplate:
        """
        update evaluation template

        Parameters
        ----------
        id : str

        name : str
            Name of the evaluation template input

        description : str
            Description of the evaluation template input

        params : typing.Optional[typing.Sequence[str]]
            Parameters for the evaluation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationTemplate
            Template updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.put_evaluations_templates_id(
                id="id",
                name="name",
                description="description",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_evaluations_templates_id(
            id, name=name, description=description, params=params, request_options=request_options
        )
        return _response.data

    async def delete_evaluations_templates_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EvaluationTemplate:
        """
        delete evaluation template

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationTemplate
            Template deleted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.delete_evaluations_templates_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_evaluations_templates_id(id, request_options=request_options)
        return _response.data

    async def get_evaluations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Evaluation]:
        """
        get evaluations

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Evaluation]
            evaluations retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.get_evaluations()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_evaluations(request_options=request_options)
        return _response.data

    async def post_evaluations(
        self,
        *,
        evaluation_template_id: str,
        enabled: typing.Optional[bool] = OMIT,
        is_critical: typing.Optional[bool] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        scenario_id: typing.Optional[str] = OMIT,
        evaluation_group_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Evaluation:
        """
        Create evaluation

        Parameters
        ----------
        evaluation_template_id : str
            ID of the associated evaluation template

        enabled : typing.Optional[bool]
            Whether the evaluation is enabled

        is_critical : typing.Optional[bool]
            Whether this is a critical evaluation

        params : typing.Optional[typing.Dict[str, typing.Any]]
            JSON parameters for the evaluation

        scenario_id : typing.Optional[str]
            Optional ID of the associated scenario

        evaluation_group_id : typing.Optional[str]
            Optional ID of the associated evaluation group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Evaluation
            Evaluation created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.post_evaluations(
                evaluation_template_id="evaluationTemplateId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_evaluations(
            evaluation_template_id=evaluation_template_id,
            enabled=enabled,
            is_critical=is_critical,
            params=params,
            scenario_id=scenario_id,
            evaluation_group_id=evaluation_group_id,
            request_options=request_options,
        )
        return _response.data

    async def get_evaluations_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Evaluation:
        """
        get evaluation

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Evaluation
            evaluation retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.get_evaluations_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_evaluations_id(id, request_options=request_options)
        return _response.data

    async def put_evaluations_id(
        self,
        id: str,
        *,
        evaluation_template_id: str,
        enabled: typing.Optional[bool] = OMIT,
        is_critical: typing.Optional[bool] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        scenario_id: typing.Optional[str] = OMIT,
        evaluation_group_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Evaluation:
        """
        Update evaluation

        Parameters
        ----------
        id : str

        evaluation_template_id : str
            ID of the associated evaluation template

        enabled : typing.Optional[bool]
            Whether the evaluation is enabled

        is_critical : typing.Optional[bool]
            Whether this is a critical evaluation

        params : typing.Optional[typing.Dict[str, typing.Any]]
            JSON parameters for the evaluation

        scenario_id : typing.Optional[str]
            Optional ID of the associated scenario

        evaluation_group_id : typing.Optional[str]
            Optional ID of the associated evaluation group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Evaluation
            Evaluation updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.put_evaluations_id(
                id="id",
                evaluation_template_id="evaluationTemplateId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_evaluations_id(
            id,
            evaluation_template_id=evaluation_template_id,
            enabled=enabled,
            is_critical=is_critical,
            params=params,
            scenario_id=scenario_id,
            evaluation_group_id=evaluation_group_id,
            request_options=request_options,
        )
        return _response.data

    async def delete_evaluations_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Evaluation:
        """
        Delete evaluation

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Evaluation
            Evaluation deleted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.delete_evaluations_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_evaluations_id(id, request_options=request_options)
        return _response.data

    async def get_evaluations_groups(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EvaluationGroup]:
        """
        Get evaluation groups

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EvaluationGroup]
            Evaluation groups retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.get_evaluations_groups()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_evaluations_groups(request_options=request_options)
        return _response.data

    async def post_evaluations_groups(
        self, *, name: str, evaluation_group_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> EvaluationGroup:
        """
        Create evaluation group

        Parameters
        ----------
        name : str
            Name of the evaluation group input

        evaluation_group_id : str
            ID of the associated evaluation group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationGroup
            Group created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.post_evaluations_groups(
                name="name",
                evaluation_group_id="evaluationGroupId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_evaluations_groups(
            name=name, evaluation_group_id=evaluation_group_id, request_options=request_options
        )
        return _response.data

    async def get_evaluations_groups_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EvaluationGroup:
        """
        Get evaluation group

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationGroup
            Evaluation group retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.get_evaluations_groups_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_evaluations_groups_id(id, request_options=request_options)
        return _response.data

    async def put_evaluations_groups_id(
        self, id: str, *, name: str, evaluation_group_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> EvaluationGroup:
        """
        Update evaluation group

        Parameters
        ----------
        id : str

        name : str
            Name of the evaluation group input

        evaluation_group_id : str
            ID of the associated evaluation group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EvaluationGroup
            Group updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.put_evaluations_groups_id(
                id="id",
                name="name",
                evaluation_group_id="evaluationGroupId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_evaluations_groups_id(
            id, name=name, evaluation_group_id=evaluation_group_id, request_options=request_options
        )
        return _response.data

    async def delete_evaluations_groups_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteEvaluationsGroupsIdResponse:
        """
        Delete evaluation group

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteEvaluationsGroupsIdResponse
            Group deleted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.delete_evaluations_groups_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_evaluations_groups_id(id, request_options=request_options)
        return _response.data

    @property
    def calls(self):
        if self._calls is None:
            from .calls.client import AsyncCallsClient

            self._calls = AsyncCallsClient(client_wrapper=self._client_wrapper)
        return self._calls

    @property
    def searches(self):
        if self._searches is None:
            from .searches.client import AsyncSearchesClient

            self._searches = AsyncSearchesClient(client_wrapper=self._client_wrapper)
        return self._searches

    @property
    def alerts(self):
        if self._alerts is None:
            from .alerts.client import AsyncAlertsClient

            self._alerts = AsyncAlertsClient(client_wrapper=self._client_wrapper)
        return self._alerts


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
