

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .action_executions.client import ActionExecutionsClient, AsyncActionExecutionsClient
    from .actions_sample_result.client import ActionsSampleResultClient, AsyncActionsSampleResultClient
    from .business_calendars.client import AsyncBusinessCalendarsClient, BusinessCalendarsClient
    from .event_triggers.client import AsyncEventTriggersClient, EventTriggersClient
    from .executions.client import AsyncExecutionsClient, ExecutionsClient
    from .schedules.client import AsyncSchedulesClient, SchedulesClient
    from .scheduling_rules.client import AsyncSchedulingRulesClient, SchedulingRulesClient
    from .settings.client import AsyncSettingsClient, SettingsClient
    from .version.client import AsyncVersionClient, VersionClient
    from .workflows.client import AsyncWorkflowsClient, WorkflowsClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
            base_url=base_url,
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
        self._action_executions: typing.Optional[ActionExecutionsClient] = None
        self._actions_sample_result: typing.Optional[ActionsSampleResultClient] = None
        self._business_calendars: typing.Optional[BusinessCalendarsClient] = None
        self._event_triggers: typing.Optional[EventTriggersClient] = None
        self._executions: typing.Optional[ExecutionsClient] = None
        self._schedules: typing.Optional[SchedulesClient] = None
        self._scheduling_rules: typing.Optional[SchedulingRulesClient] = None
        self._settings: typing.Optional[SettingsClient] = None
        self._version: typing.Optional[VersionClient] = None
        self._workflows: typing.Optional[WorkflowsClient] = None

    @property
    def action_executions(self):
        if self._action_executions is None:
            from .action_executions.client import ActionExecutionsClient

            self._action_executions = ActionExecutionsClient(client_wrapper=self._client_wrapper)
        return self._action_executions

    @property
    def actions_sample_result(self):
        if self._actions_sample_result is None:
            from .actions_sample_result.client import ActionsSampleResultClient

            self._actions_sample_result = ActionsSampleResultClient(client_wrapper=self._client_wrapper)
        return self._actions_sample_result

    @property
    def business_calendars(self):
        if self._business_calendars is None:
            from .business_calendars.client import BusinessCalendarsClient

            self._business_calendars = BusinessCalendarsClient(client_wrapper=self._client_wrapper)
        return self._business_calendars

    @property
    def event_triggers(self):
        if self._event_triggers is None:
            from .event_triggers.client import EventTriggersClient

            self._event_triggers = EventTriggersClient(client_wrapper=self._client_wrapper)
        return self._event_triggers

    @property
    def executions(self):
        if self._executions is None:
            from .executions.client import ExecutionsClient

            self._executions = ExecutionsClient(client_wrapper=self._client_wrapper)
        return self._executions

    @property
    def schedules(self):
        if self._schedules is None:
            from .schedules.client import SchedulesClient

            self._schedules = SchedulesClient(client_wrapper=self._client_wrapper)
        return self._schedules

    @property
    def scheduling_rules(self):
        if self._scheduling_rules is None:
            from .scheduling_rules.client import SchedulingRulesClient

            self._scheduling_rules = SchedulingRulesClient(client_wrapper=self._client_wrapper)
        return self._scheduling_rules

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import SettingsClient

            self._settings = SettingsClient(client_wrapper=self._client_wrapper)
        return self._settings

    @property
    def version(self):
        if self._version is None:
            from .version.client import VersionClient

            self._version = VersionClient(client_wrapper=self._client_wrapper)
        return self._version

    @property
    def workflows(self):
        if self._workflows is None:
            from .workflows.client import WorkflowsClient

            self._workflows = WorkflowsClient(client_wrapper=self._client_wrapper)
        return self._workflows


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
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
            base_url=base_url,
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
        self._action_executions: typing.Optional[AsyncActionExecutionsClient] = None
        self._actions_sample_result: typing.Optional[AsyncActionsSampleResultClient] = None
        self._business_calendars: typing.Optional[AsyncBusinessCalendarsClient] = None
        self._event_triggers: typing.Optional[AsyncEventTriggersClient] = None
        self._executions: typing.Optional[AsyncExecutionsClient] = None
        self._schedules: typing.Optional[AsyncSchedulesClient] = None
        self._scheduling_rules: typing.Optional[AsyncSchedulingRulesClient] = None
        self._settings: typing.Optional[AsyncSettingsClient] = None
        self._version: typing.Optional[AsyncVersionClient] = None
        self._workflows: typing.Optional[AsyncWorkflowsClient] = None

    @property
    def action_executions(self):
        if self._action_executions is None:
            from .action_executions.client import AsyncActionExecutionsClient

            self._action_executions = AsyncActionExecutionsClient(client_wrapper=self._client_wrapper)
        return self._action_executions

    @property
    def actions_sample_result(self):
        if self._actions_sample_result is None:
            from .actions_sample_result.client import AsyncActionsSampleResultClient

            self._actions_sample_result = AsyncActionsSampleResultClient(client_wrapper=self._client_wrapper)
        return self._actions_sample_result

    @property
    def business_calendars(self):
        if self._business_calendars is None:
            from .business_calendars.client import AsyncBusinessCalendarsClient

            self._business_calendars = AsyncBusinessCalendarsClient(client_wrapper=self._client_wrapper)
        return self._business_calendars

    @property
    def event_triggers(self):
        if self._event_triggers is None:
            from .event_triggers.client import AsyncEventTriggersClient

            self._event_triggers = AsyncEventTriggersClient(client_wrapper=self._client_wrapper)
        return self._event_triggers

    @property
    def executions(self):
        if self._executions is None:
            from .executions.client import AsyncExecutionsClient

            self._executions = AsyncExecutionsClient(client_wrapper=self._client_wrapper)
        return self._executions

    @property
    def schedules(self):
        if self._schedules is None:
            from .schedules.client import AsyncSchedulesClient

            self._schedules = AsyncSchedulesClient(client_wrapper=self._client_wrapper)
        return self._schedules

    @property
    def scheduling_rules(self):
        if self._scheduling_rules is None:
            from .scheduling_rules.client import AsyncSchedulingRulesClient

            self._scheduling_rules = AsyncSchedulingRulesClient(client_wrapper=self._client_wrapper)
        return self._scheduling_rules

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import AsyncSettingsClient

            self._settings = AsyncSettingsClient(client_wrapper=self._client_wrapper)
        return self._settings

    @property
    def version(self):
        if self._version is None:
            from .version.client import AsyncVersionClient

            self._version = AsyncVersionClient(client_wrapper=self._client_wrapper)
        return self._version

    @property
    def workflows(self):
        if self._workflows is None:
            from .workflows.client import AsyncWorkflowsClient

            self._workflows = AsyncWorkflowsClient(client_wrapper=self._client_wrapper)
        return self._workflows
