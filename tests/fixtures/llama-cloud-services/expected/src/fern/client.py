

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .alpha.client import AlphaClient, AsyncAlphaClient
    from .beta.client import AsyncBetaClient, BetaClient
    from .classifier.client import AsyncClassifierClient, ClassifierClient
    from .data_sinks.client import AsyncDataSinksClient, DataSinksClient
    from .data_sources.client import AsyncDataSourcesClient, DataSourcesClient
    from .embedding_model_configs.client import AsyncEmbeddingModelConfigsClient, EmbeddingModelConfigsClient
    from .files.client import AsyncFilesClient, FilesClient
    from .llama_extract.client import AsyncLlamaExtractClient, LlamaExtractClient
    from .organizations.client import AsyncOrganizationsClient, OrganizationsClient
    from .page_figures.client import AsyncPageFiguresClient, PageFiguresClient
    from .page_screenshots.client import AsyncPageScreenshotsClient, PageScreenshotsClient
    from .parsing.client import AsyncParsingClient, ParsingClient
    from .pipeline_data_sources.client import AsyncPipelineDataSourcesClient, PipelineDataSourcesClient
    from .pipeline_files.client import AsyncPipelineFilesClient, PipelineFilesClient
    from .pipelines.client import AsyncPipelinesClient, PipelinesClient
    from .projects.client import AsyncProjectsClient, ProjectsClient
    from .retrievers.client import AsyncRetrieversClient, RetrieversClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
        self._data_sinks: typing.Optional[DataSinksClient] = None
        self._data_sources: typing.Optional[DataSourcesClient] = None
        self._embedding_model_configs: typing.Optional[EmbeddingModelConfigsClient] = None
        self._organizations: typing.Optional[OrganizationsClient] = None
        self._projects: typing.Optional[ProjectsClient] = None
        self._page_screenshots: typing.Optional[PageScreenshotsClient] = None
        self._page_figures: typing.Optional[PageFiguresClient] = None
        self._files: typing.Optional[FilesClient] = None
        self._pipelines: typing.Optional[PipelinesClient] = None
        self._pipeline_data_sources: typing.Optional[PipelineDataSourcesClient] = None
        self._pipeline_files: typing.Optional[PipelineFilesClient] = None
        self._retrievers: typing.Optional[RetrieversClient] = None
        self._parsing: typing.Optional[ParsingClient] = None
        self._classifier: typing.Optional[ClassifierClient] = None
        self._llama_extract: typing.Optional[LlamaExtractClient] = None
        self._beta: typing.Optional[BetaClient] = None
        self._alpha: typing.Optional[AlphaClient] = None

    @property
    def data_sinks(self):
        if self._data_sinks is None:
            from .data_sinks.client import DataSinksClient

            self._data_sinks = DataSinksClient(client_wrapper=self._client_wrapper)
        return self._data_sinks

    @property
    def data_sources(self):
        if self._data_sources is None:
            from .data_sources.client import DataSourcesClient

            self._data_sources = DataSourcesClient(client_wrapper=self._client_wrapper)
        return self._data_sources

    @property
    def embedding_model_configs(self):
        if self._embedding_model_configs is None:
            from .embedding_model_configs.client import EmbeddingModelConfigsClient

            self._embedding_model_configs = EmbeddingModelConfigsClient(client_wrapper=self._client_wrapper)
        return self._embedding_model_configs

    @property
    def organizations(self):
        if self._organizations is None:
            from .organizations.client import OrganizationsClient

            self._organizations = OrganizationsClient(client_wrapper=self._client_wrapper)
        return self._organizations

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import ProjectsClient

            self._projects = ProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def page_screenshots(self):
        if self._page_screenshots is None:
            from .page_screenshots.client import PageScreenshotsClient

            self._page_screenshots = PageScreenshotsClient(client_wrapper=self._client_wrapper)
        return self._page_screenshots

    @property
    def page_figures(self):
        if self._page_figures is None:
            from .page_figures.client import PageFiguresClient

            self._page_figures = PageFiguresClient(client_wrapper=self._client_wrapper)
        return self._page_figures

    @property
    def files(self):
        if self._files is None:
            from .files.client import FilesClient

            self._files = FilesClient(client_wrapper=self._client_wrapper)
        return self._files

    @property
    def pipelines(self):
        if self._pipelines is None:
            from .pipelines.client import PipelinesClient

            self._pipelines = PipelinesClient(client_wrapper=self._client_wrapper)
        return self._pipelines

    @property
    def pipeline_data_sources(self):
        if self._pipeline_data_sources is None:
            from .pipeline_data_sources.client import PipelineDataSourcesClient

            self._pipeline_data_sources = PipelineDataSourcesClient(client_wrapper=self._client_wrapper)
        return self._pipeline_data_sources

    @property
    def pipeline_files(self):
        if self._pipeline_files is None:
            from .pipeline_files.client import PipelineFilesClient

            self._pipeline_files = PipelineFilesClient(client_wrapper=self._client_wrapper)
        return self._pipeline_files

    @property
    def retrievers(self):
        if self._retrievers is None:
            from .retrievers.client import RetrieversClient

            self._retrievers = RetrieversClient(client_wrapper=self._client_wrapper)
        return self._retrievers

    @property
    def parsing(self):
        if self._parsing is None:
            from .parsing.client import ParsingClient

            self._parsing = ParsingClient(client_wrapper=self._client_wrapper)
        return self._parsing

    @property
    def classifier(self):
        if self._classifier is None:
            from .classifier.client import ClassifierClient

            self._classifier = ClassifierClient(client_wrapper=self._client_wrapper)
        return self._classifier

    @property
    def llama_extract(self):
        if self._llama_extract is None:
            from .llama_extract.client import LlamaExtractClient

            self._llama_extract = LlamaExtractClient(client_wrapper=self._client_wrapper)
        return self._llama_extract

    @property
    def beta(self):
        if self._beta is None:
            from .beta.client import BetaClient

            self._beta = BetaClient(client_wrapper=self._client_wrapper)
        return self._beta

    @property
    def alpha(self):
        if self._alpha is None:
            from .alpha.client import AlphaClient

            self._alpha = AlphaClient(client_wrapper=self._client_wrapper)
        return self._alpha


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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
        self._data_sinks: typing.Optional[AsyncDataSinksClient] = None
        self._data_sources: typing.Optional[AsyncDataSourcesClient] = None
        self._embedding_model_configs: typing.Optional[AsyncEmbeddingModelConfigsClient] = None
        self._organizations: typing.Optional[AsyncOrganizationsClient] = None
        self._projects: typing.Optional[AsyncProjectsClient] = None
        self._page_screenshots: typing.Optional[AsyncPageScreenshotsClient] = None
        self._page_figures: typing.Optional[AsyncPageFiguresClient] = None
        self._files: typing.Optional[AsyncFilesClient] = None
        self._pipelines: typing.Optional[AsyncPipelinesClient] = None
        self._pipeline_data_sources: typing.Optional[AsyncPipelineDataSourcesClient] = None
        self._pipeline_files: typing.Optional[AsyncPipelineFilesClient] = None
        self._retrievers: typing.Optional[AsyncRetrieversClient] = None
        self._parsing: typing.Optional[AsyncParsingClient] = None
        self._classifier: typing.Optional[AsyncClassifierClient] = None
        self._llama_extract: typing.Optional[AsyncLlamaExtractClient] = None
        self._beta: typing.Optional[AsyncBetaClient] = None
        self._alpha: typing.Optional[AsyncAlphaClient] = None

    @property
    def data_sinks(self):
        if self._data_sinks is None:
            from .data_sinks.client import AsyncDataSinksClient

            self._data_sinks = AsyncDataSinksClient(client_wrapper=self._client_wrapper)
        return self._data_sinks

    @property
    def data_sources(self):
        if self._data_sources is None:
            from .data_sources.client import AsyncDataSourcesClient

            self._data_sources = AsyncDataSourcesClient(client_wrapper=self._client_wrapper)
        return self._data_sources

    @property
    def embedding_model_configs(self):
        if self._embedding_model_configs is None:
            from .embedding_model_configs.client import AsyncEmbeddingModelConfigsClient

            self._embedding_model_configs = AsyncEmbeddingModelConfigsClient(client_wrapper=self._client_wrapper)
        return self._embedding_model_configs

    @property
    def organizations(self):
        if self._organizations is None:
            from .organizations.client import AsyncOrganizationsClient

            self._organizations = AsyncOrganizationsClient(client_wrapper=self._client_wrapper)
        return self._organizations

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import AsyncProjectsClient

            self._projects = AsyncProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def page_screenshots(self):
        if self._page_screenshots is None:
            from .page_screenshots.client import AsyncPageScreenshotsClient

            self._page_screenshots = AsyncPageScreenshotsClient(client_wrapper=self._client_wrapper)
        return self._page_screenshots

    @property
    def page_figures(self):
        if self._page_figures is None:
            from .page_figures.client import AsyncPageFiguresClient

            self._page_figures = AsyncPageFiguresClient(client_wrapper=self._client_wrapper)
        return self._page_figures

    @property
    def files(self):
        if self._files is None:
            from .files.client import AsyncFilesClient

            self._files = AsyncFilesClient(client_wrapper=self._client_wrapper)
        return self._files

    @property
    def pipelines(self):
        if self._pipelines is None:
            from .pipelines.client import AsyncPipelinesClient

            self._pipelines = AsyncPipelinesClient(client_wrapper=self._client_wrapper)
        return self._pipelines

    @property
    def pipeline_data_sources(self):
        if self._pipeline_data_sources is None:
            from .pipeline_data_sources.client import AsyncPipelineDataSourcesClient

            self._pipeline_data_sources = AsyncPipelineDataSourcesClient(client_wrapper=self._client_wrapper)
        return self._pipeline_data_sources

    @property
    def pipeline_files(self):
        if self._pipeline_files is None:
            from .pipeline_files.client import AsyncPipelineFilesClient

            self._pipeline_files = AsyncPipelineFilesClient(client_wrapper=self._client_wrapper)
        return self._pipeline_files

    @property
    def retrievers(self):
        if self._retrievers is None:
            from .retrievers.client import AsyncRetrieversClient

            self._retrievers = AsyncRetrieversClient(client_wrapper=self._client_wrapper)
        return self._retrievers

    @property
    def parsing(self):
        if self._parsing is None:
            from .parsing.client import AsyncParsingClient

            self._parsing = AsyncParsingClient(client_wrapper=self._client_wrapper)
        return self._parsing

    @property
    def classifier(self):
        if self._classifier is None:
            from .classifier.client import AsyncClassifierClient

            self._classifier = AsyncClassifierClient(client_wrapper=self._client_wrapper)
        return self._classifier

    @property
    def llama_extract(self):
        if self._llama_extract is None:
            from .llama_extract.client import AsyncLlamaExtractClient

            self._llama_extract = AsyncLlamaExtractClient(client_wrapper=self._client_wrapper)
        return self._llama_extract

    @property
    def beta(self):
        if self._beta is None:
            from .beta.client import AsyncBetaClient

            self._beta = AsyncBetaClient(client_wrapper=self._client_wrapper)
        return self._beta

    @property
    def alpha(self):
        if self._alpha is None:
            from .alpha.client import AsyncAlphaClient

            self._alpha = AsyncAlphaClient(client_wrapper=self._client_wrapper)
        return self._alpha
