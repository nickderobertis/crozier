

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .alerts.client import AlertsClient, AsyncAlertsClient
    from .market.client import AsyncMarketClient, MarketClient
    from .modifiers.client import AsyncModifiersClient, ModifiersClient
    from .operators.client import AsyncOperatorsClient, OperatorsClient
    from .publishers.client import AsyncPublishersClient, PublishersClient
    from .system.client import AsyncSystemClient, SystemClient
    from .targets.client import AsyncTargetsClient, TargetsClient
    from .template.client import AsyncTemplateClient, TemplateClient
    from .templates.client import AsyncTemplatesClient, TemplatesClient
    from .triggers.client import AsyncTriggersClient, TriggersClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.PRODUCTION



    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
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
        environment: FernApiEnvironment = FernApiEnvironment.PRODUCTION,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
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
        self._system: typing.Optional[SystemClient] = None
        self._alerts: typing.Optional[AlertsClient] = None
        self._templates: typing.Optional[TemplatesClient] = None
        self._template: typing.Optional[TemplateClient] = None
        self._market: typing.Optional[MarketClient] = None
        self._targets: typing.Optional[TargetsClient] = None
        self._operators: typing.Optional[OperatorsClient] = None
        self._modifiers: typing.Optional[ModifiersClient] = None
        self._publishers: typing.Optional[PublishersClient] = None
        self._triggers: typing.Optional[TriggersClient] = None

    @property
    def system(self):
        if self._system is None:
            from .system.client import SystemClient

            self._system = SystemClient(client_wrapper=self._client_wrapper)
        return self._system

    @property
    def alerts(self):
        if self._alerts is None:
            from .alerts.client import AlertsClient

            self._alerts = AlertsClient(client_wrapper=self._client_wrapper)
        return self._alerts

    @property
    def templates(self):
        if self._templates is None:
            from .templates.client import TemplatesClient

            self._templates = TemplatesClient(client_wrapper=self._client_wrapper)
        return self._templates

    @property
    def template(self):
        if self._template is None:
            from .template.client import TemplateClient

            self._template = TemplateClient(client_wrapper=self._client_wrapper)
        return self._template

    @property
    def market(self):
        if self._market is None:
            from .market.client import MarketClient

            self._market = MarketClient(client_wrapper=self._client_wrapper)
        return self._market

    @property
    def targets(self):
        if self._targets is None:
            from .targets.client import TargetsClient

            self._targets = TargetsClient(client_wrapper=self._client_wrapper)
        return self._targets

    @property
    def operators(self):
        if self._operators is None:
            from .operators.client import OperatorsClient

            self._operators = OperatorsClient(client_wrapper=self._client_wrapper)
        return self._operators

    @property
    def modifiers(self):
        if self._modifiers is None:
            from .modifiers.client import ModifiersClient

            self._modifiers = ModifiersClient(client_wrapper=self._client_wrapper)
        return self._modifiers

    @property
    def publishers(self):
        if self._publishers is None:
            from .publishers.client import PublishersClient

            self._publishers = PublishersClient(client_wrapper=self._client_wrapper)
        return self._publishers

    @property
    def triggers(self):
        if self._triggers is None:
            from .triggers.client import TriggersClient

            self._triggers = TriggersClient(client_wrapper=self._client_wrapper)
        return self._triggers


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



        Defaults to FernApiEnvironment.PRODUCTION



    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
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
        environment: FernApiEnvironment = FernApiEnvironment.PRODUCTION,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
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
        self._system: typing.Optional[AsyncSystemClient] = None
        self._alerts: typing.Optional[AsyncAlertsClient] = None
        self._templates: typing.Optional[AsyncTemplatesClient] = None
        self._template: typing.Optional[AsyncTemplateClient] = None
        self._market: typing.Optional[AsyncMarketClient] = None
        self._targets: typing.Optional[AsyncTargetsClient] = None
        self._operators: typing.Optional[AsyncOperatorsClient] = None
        self._modifiers: typing.Optional[AsyncModifiersClient] = None
        self._publishers: typing.Optional[AsyncPublishersClient] = None
        self._triggers: typing.Optional[AsyncTriggersClient] = None

    @property
    def system(self):
        if self._system is None:
            from .system.client import AsyncSystemClient

            self._system = AsyncSystemClient(client_wrapper=self._client_wrapper)
        return self._system

    @property
    def alerts(self):
        if self._alerts is None:
            from .alerts.client import AsyncAlertsClient

            self._alerts = AsyncAlertsClient(client_wrapper=self._client_wrapper)
        return self._alerts

    @property
    def templates(self):
        if self._templates is None:
            from .templates.client import AsyncTemplatesClient

            self._templates = AsyncTemplatesClient(client_wrapper=self._client_wrapper)
        return self._templates

    @property
    def template(self):
        if self._template is None:
            from .template.client import AsyncTemplateClient

            self._template = AsyncTemplateClient(client_wrapper=self._client_wrapper)
        return self._template

    @property
    def market(self):
        if self._market is None:
            from .market.client import AsyncMarketClient

            self._market = AsyncMarketClient(client_wrapper=self._client_wrapper)
        return self._market

    @property
    def targets(self):
        if self._targets is None:
            from .targets.client import AsyncTargetsClient

            self._targets = AsyncTargetsClient(client_wrapper=self._client_wrapper)
        return self._targets

    @property
    def operators(self):
        if self._operators is None:
            from .operators.client import AsyncOperatorsClient

            self._operators = AsyncOperatorsClient(client_wrapper=self._client_wrapper)
        return self._operators

    @property
    def modifiers(self):
        if self._modifiers is None:
            from .modifiers.client import AsyncModifiersClient

            self._modifiers = AsyncModifiersClient(client_wrapper=self._client_wrapper)
        return self._modifiers

    @property
    def publishers(self):
        if self._publishers is None:
            from .publishers.client import AsyncPublishersClient

            self._publishers = AsyncPublishersClient(client_wrapper=self._client_wrapper)
        return self._publishers

    @property
    def triggers(self):
        if self._triggers is None:
            from .triggers.client import AsyncTriggersClient

            self._triggers = AsyncTriggersClient(client_wrapper=self._client_wrapper)
        return self._triggers


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
