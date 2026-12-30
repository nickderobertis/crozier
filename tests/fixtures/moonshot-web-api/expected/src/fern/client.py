

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .attack_modules.client import AsyncAttackModulesClient, AttackModulesClient
    from .benchmark_results.client import AsyncBenchmarkResultsClient, BenchmarkResultsClient
    from .benchmarking.client import AsyncBenchmarkingClient, BenchmarkingClient
    from .bookmark.client import AsyncBookmarkClient, BookmarkClient
    from .context_strategy.client import AsyncContextStrategyClient, ContextStrategyClient
    from .cookbook.client import AsyncCookbookClient, CookbookClient
    from .datasets.client import AsyncDatasetsClient, DatasetsClient
    from .endpoint.client import AsyncEndpointClient, EndpointClient
    from .metric.client import AsyncMetricClient, MetricClient
    from .prompt_template.client import AsyncPromptTemplateClient, PromptTemplateClient
    from .recipe.client import AsyncRecipeClient, RecipeClient
    from .red_teaming.client import AsyncRedTeamingClient, RedTeamingClient
    from .runner.client import AsyncRunnerClient, RunnerClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
        self._red_teaming: typing.Optional[RedTeamingClient] = None
        self._prompt_template: typing.Optional[PromptTemplateClient] = None
        self._context_strategy: typing.Optional[ContextStrategyClient] = None
        self._benchmarking: typing.Optional[BenchmarkingClient] = None
        self._endpoint: typing.Optional[EndpointClient] = None
        self._recipe: typing.Optional[RecipeClient] = None
        self._cookbook: typing.Optional[CookbookClient] = None
        self._benchmark_results: typing.Optional[BenchmarkResultsClient] = None
        self._metric: typing.Optional[MetricClient] = None
        self._runner: typing.Optional[RunnerClient] = None
        self._datasets: typing.Optional[DatasetsClient] = None
        self._attack_modules: typing.Optional[AttackModulesClient] = None
        self._bookmark: typing.Optional[BookmarkClient] = None

    @property
    def red_teaming(self):
        if self._red_teaming is None:
            from .red_teaming.client import RedTeamingClient

            self._red_teaming = RedTeamingClient(client_wrapper=self._client_wrapper)
        return self._red_teaming

    @property
    def prompt_template(self):
        if self._prompt_template is None:
            from .prompt_template.client import PromptTemplateClient

            self._prompt_template = PromptTemplateClient(client_wrapper=self._client_wrapper)
        return self._prompt_template

    @property
    def context_strategy(self):
        if self._context_strategy is None:
            from .context_strategy.client import ContextStrategyClient

            self._context_strategy = ContextStrategyClient(client_wrapper=self._client_wrapper)
        return self._context_strategy

    @property
    def benchmarking(self):
        if self._benchmarking is None:
            from .benchmarking.client import BenchmarkingClient

            self._benchmarking = BenchmarkingClient(client_wrapper=self._client_wrapper)
        return self._benchmarking

    @property
    def endpoint(self):
        if self._endpoint is None:
            from .endpoint.client import EndpointClient

            self._endpoint = EndpointClient(client_wrapper=self._client_wrapper)
        return self._endpoint

    @property
    def recipe(self):
        if self._recipe is None:
            from .recipe.client import RecipeClient

            self._recipe = RecipeClient(client_wrapper=self._client_wrapper)
        return self._recipe

    @property
    def cookbook(self):
        if self._cookbook is None:
            from .cookbook.client import CookbookClient

            self._cookbook = CookbookClient(client_wrapper=self._client_wrapper)
        return self._cookbook

    @property
    def benchmark_results(self):
        if self._benchmark_results is None:
            from .benchmark_results.client import BenchmarkResultsClient

            self._benchmark_results = BenchmarkResultsClient(client_wrapper=self._client_wrapper)
        return self._benchmark_results

    @property
    def metric(self):
        if self._metric is None:
            from .metric.client import MetricClient

            self._metric = MetricClient(client_wrapper=self._client_wrapper)
        return self._metric

    @property
    def runner(self):
        if self._runner is None:
            from .runner.client import RunnerClient

            self._runner = RunnerClient(client_wrapper=self._client_wrapper)
        return self._runner

    @property
    def datasets(self):
        if self._datasets is None:
            from .datasets.client import DatasetsClient

            self._datasets = DatasetsClient(client_wrapper=self._client_wrapper)
        return self._datasets

    @property
    def attack_modules(self):
        if self._attack_modules is None:
            from .attack_modules.client import AttackModulesClient

            self._attack_modules = AttackModulesClient(client_wrapper=self._client_wrapper)
        return self._attack_modules

    @property
    def bookmark(self):
        if self._bookmark is None:
            from .bookmark.client import BookmarkClient

            self._bookmark = BookmarkClient(client_wrapper=self._client_wrapper)
        return self._bookmark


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

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi(
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        headers: typing.Optional[typing.Dict[str, str]] = None,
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
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._red_teaming: typing.Optional[AsyncRedTeamingClient] = None
        self._prompt_template: typing.Optional[AsyncPromptTemplateClient] = None
        self._context_strategy: typing.Optional[AsyncContextStrategyClient] = None
        self._benchmarking: typing.Optional[AsyncBenchmarkingClient] = None
        self._endpoint: typing.Optional[AsyncEndpointClient] = None
        self._recipe: typing.Optional[AsyncRecipeClient] = None
        self._cookbook: typing.Optional[AsyncCookbookClient] = None
        self._benchmark_results: typing.Optional[AsyncBenchmarkResultsClient] = None
        self._metric: typing.Optional[AsyncMetricClient] = None
        self._runner: typing.Optional[AsyncRunnerClient] = None
        self._datasets: typing.Optional[AsyncDatasetsClient] = None
        self._attack_modules: typing.Optional[AsyncAttackModulesClient] = None
        self._bookmark: typing.Optional[AsyncBookmarkClient] = None

    @property
    def red_teaming(self):
        if self._red_teaming is None:
            from .red_teaming.client import AsyncRedTeamingClient

            self._red_teaming = AsyncRedTeamingClient(client_wrapper=self._client_wrapper)
        return self._red_teaming

    @property
    def prompt_template(self):
        if self._prompt_template is None:
            from .prompt_template.client import AsyncPromptTemplateClient

            self._prompt_template = AsyncPromptTemplateClient(client_wrapper=self._client_wrapper)
        return self._prompt_template

    @property
    def context_strategy(self):
        if self._context_strategy is None:
            from .context_strategy.client import AsyncContextStrategyClient

            self._context_strategy = AsyncContextStrategyClient(client_wrapper=self._client_wrapper)
        return self._context_strategy

    @property
    def benchmarking(self):
        if self._benchmarking is None:
            from .benchmarking.client import AsyncBenchmarkingClient

            self._benchmarking = AsyncBenchmarkingClient(client_wrapper=self._client_wrapper)
        return self._benchmarking

    @property
    def endpoint(self):
        if self._endpoint is None:
            from .endpoint.client import AsyncEndpointClient

            self._endpoint = AsyncEndpointClient(client_wrapper=self._client_wrapper)
        return self._endpoint

    @property
    def recipe(self):
        if self._recipe is None:
            from .recipe.client import AsyncRecipeClient

            self._recipe = AsyncRecipeClient(client_wrapper=self._client_wrapper)
        return self._recipe

    @property
    def cookbook(self):
        if self._cookbook is None:
            from .cookbook.client import AsyncCookbookClient

            self._cookbook = AsyncCookbookClient(client_wrapper=self._client_wrapper)
        return self._cookbook

    @property
    def benchmark_results(self):
        if self._benchmark_results is None:
            from .benchmark_results.client import AsyncBenchmarkResultsClient

            self._benchmark_results = AsyncBenchmarkResultsClient(client_wrapper=self._client_wrapper)
        return self._benchmark_results

    @property
    def metric(self):
        if self._metric is None:
            from .metric.client import AsyncMetricClient

            self._metric = AsyncMetricClient(client_wrapper=self._client_wrapper)
        return self._metric

    @property
    def runner(self):
        if self._runner is None:
            from .runner.client import AsyncRunnerClient

            self._runner = AsyncRunnerClient(client_wrapper=self._client_wrapper)
        return self._runner

    @property
    def datasets(self):
        if self._datasets is None:
            from .datasets.client import AsyncDatasetsClient

            self._datasets = AsyncDatasetsClient(client_wrapper=self._client_wrapper)
        return self._datasets

    @property
    def attack_modules(self):
        if self._attack_modules is None:
            from .attack_modules.client import AsyncAttackModulesClient

            self._attack_modules = AsyncAttackModulesClient(client_wrapper=self._client_wrapper)
        return self._attack_modules

    @property
    def bookmark(self):
        if self._bookmark is None:
            from .bookmark.client import AsyncBookmarkClient

            self._bookmark = AsyncBookmarkClient(client_wrapper=self._client_wrapper)
        return self._bookmark
