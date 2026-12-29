

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .adaptation.client import AdaptationClient, AsyncAdaptationClient
    from .artifacts.client import ArtifactsClient, AsyncArtifactsClient
    from .dataset_research.client import AsyncDatasetResearchClient, DatasetResearchClient
    from .datasets.client import AsyncDatasetsClient, DatasetsClient
    from .events.client import AsyncEventsClient, EventsClient
    from .experiments.client import AsyncExperimentsClient, ExperimentsClient
    from .exports.client import AsyncExportsClient, ExportsClient
    from .hardware_costs.client import AsyncHardwareCostsClient, HardwareCostsClient
    from .measurements.client import AsyncMeasurementsClient, MeasurementsClient
    from .metrics.client import AsyncMetricsClient, MetricsClient
    from .publication_figures.client import AsyncPublicationFiguresClient, PublicationFiguresClient
    from .results.client import AsyncResultsClient, ResultsClient
    from .runs.client import AsyncRunsClient, RunsClient
    from .session.client import AsyncSessionClient, SessionClient
    from .settings.client import AsyncSettingsClient, SettingsClient
    from .signal_analyzer.client import AsyncSignalAnalyzerClient, SignalAnalyzerClient
    from .signal_generator.client import AsyncSignalGeneratorClient, SignalGeneratorClient
    from .sweeps.client import AsyncSweepsClient, SweepsClient
    from .system.client import AsyncSystemClient, SystemClient
    from .virtual_pa_library.client import AsyncVirtualPaLibraryClient, VirtualPaLibraryClient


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
        self._adaptation: typing.Optional[AdaptationClient] = None
        self._artifacts: typing.Optional[ArtifactsClient] = None
        self._dataset_research: typing.Optional[DatasetResearchClient] = None
        self._datasets: typing.Optional[DatasetsClient] = None
        self._signal_generator: typing.Optional[SignalGeneratorClient] = None
        self._exports: typing.Optional[ExportsClient] = None
        self._experiments: typing.Optional[ExperimentsClient] = None
        self._publication_figures: typing.Optional[PublicationFiguresClient] = None
        self._results: typing.Optional[ResultsClient] = None
        self._hardware_costs: typing.Optional[HardwareCostsClient] = None
        self._measurements: typing.Optional[MeasurementsClient] = None
        self._metrics: typing.Optional[MetricsClient] = None
        self._system: typing.Optional[SystemClient] = None
        self._virtual_pa_library: typing.Optional[VirtualPaLibraryClient] = None
        self._runs: typing.Optional[RunsClient] = None
        self._events: typing.Optional[EventsClient] = None
        self._session: typing.Optional[SessionClient] = None
        self._settings: typing.Optional[SettingsClient] = None
        self._signal_analyzer: typing.Optional[SignalAnalyzerClient] = None
        self._sweeps: typing.Optional[SweepsClient] = None

    @property
    def adaptation(self):
        if self._adaptation is None:
            from .adaptation.client import AdaptationClient

            self._adaptation = AdaptationClient(client_wrapper=self._client_wrapper)
        return self._adaptation

    @property
    def artifacts(self):
        if self._artifacts is None:
            from .artifacts.client import ArtifactsClient

            self._artifacts = ArtifactsClient(client_wrapper=self._client_wrapper)
        return self._artifacts

    @property
    def dataset_research(self):
        if self._dataset_research is None:
            from .dataset_research.client import DatasetResearchClient

            self._dataset_research = DatasetResearchClient(client_wrapper=self._client_wrapper)
        return self._dataset_research

    @property
    def datasets(self):
        if self._datasets is None:
            from .datasets.client import DatasetsClient

            self._datasets = DatasetsClient(client_wrapper=self._client_wrapper)
        return self._datasets

    @property
    def signal_generator(self):
        if self._signal_generator is None:
            from .signal_generator.client import SignalGeneratorClient

            self._signal_generator = SignalGeneratorClient(client_wrapper=self._client_wrapper)
        return self._signal_generator

    @property
    def exports(self):
        if self._exports is None:
            from .exports.client import ExportsClient

            self._exports = ExportsClient(client_wrapper=self._client_wrapper)
        return self._exports

    @property
    def experiments(self):
        if self._experiments is None:
            from .experiments.client import ExperimentsClient

            self._experiments = ExperimentsClient(client_wrapper=self._client_wrapper)
        return self._experiments

    @property
    def publication_figures(self):
        if self._publication_figures is None:
            from .publication_figures.client import PublicationFiguresClient

            self._publication_figures = PublicationFiguresClient(client_wrapper=self._client_wrapper)
        return self._publication_figures

    @property
    def results(self):
        if self._results is None:
            from .results.client import ResultsClient

            self._results = ResultsClient(client_wrapper=self._client_wrapper)
        return self._results

    @property
    def hardware_costs(self):
        if self._hardware_costs is None:
            from .hardware_costs.client import HardwareCostsClient

            self._hardware_costs = HardwareCostsClient(client_wrapper=self._client_wrapper)
        return self._hardware_costs

    @property
    def measurements(self):
        if self._measurements is None:
            from .measurements.client import MeasurementsClient

            self._measurements = MeasurementsClient(client_wrapper=self._client_wrapper)
        return self._measurements

    @property
    def metrics(self):
        if self._metrics is None:
            from .metrics.client import MetricsClient

            self._metrics = MetricsClient(client_wrapper=self._client_wrapper)
        return self._metrics

    @property
    def system(self):
        if self._system is None:
            from .system.client import SystemClient

            self._system = SystemClient(client_wrapper=self._client_wrapper)
        return self._system

    @property
    def virtual_pa_library(self):
        if self._virtual_pa_library is None:
            from .virtual_pa_library.client import VirtualPaLibraryClient

            self._virtual_pa_library = VirtualPaLibraryClient(client_wrapper=self._client_wrapper)
        return self._virtual_pa_library

    @property
    def runs(self):
        if self._runs is None:
            from .runs.client import RunsClient

            self._runs = RunsClient(client_wrapper=self._client_wrapper)
        return self._runs

    @property
    def events(self):
        if self._events is None:
            from .events.client import EventsClient

            self._events = EventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def session(self):
        if self._session is None:
            from .session.client import SessionClient

            self._session = SessionClient(client_wrapper=self._client_wrapper)
        return self._session

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import SettingsClient

            self._settings = SettingsClient(client_wrapper=self._client_wrapper)
        return self._settings

    @property
    def signal_analyzer(self):
        if self._signal_analyzer is None:
            from .signal_analyzer.client import SignalAnalyzerClient

            self._signal_analyzer = SignalAnalyzerClient(client_wrapper=self._client_wrapper)
        return self._signal_analyzer

    @property
    def sweeps(self):
        if self._sweeps is None:
            from .sweeps.client import SweepsClient

            self._sweeps = SweepsClient(client_wrapper=self._client_wrapper)
        return self._sweeps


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
        self._adaptation: typing.Optional[AsyncAdaptationClient] = None
        self._artifacts: typing.Optional[AsyncArtifactsClient] = None
        self._dataset_research: typing.Optional[AsyncDatasetResearchClient] = None
        self._datasets: typing.Optional[AsyncDatasetsClient] = None
        self._signal_generator: typing.Optional[AsyncSignalGeneratorClient] = None
        self._exports: typing.Optional[AsyncExportsClient] = None
        self._experiments: typing.Optional[AsyncExperimentsClient] = None
        self._publication_figures: typing.Optional[AsyncPublicationFiguresClient] = None
        self._results: typing.Optional[AsyncResultsClient] = None
        self._hardware_costs: typing.Optional[AsyncHardwareCostsClient] = None
        self._measurements: typing.Optional[AsyncMeasurementsClient] = None
        self._metrics: typing.Optional[AsyncMetricsClient] = None
        self._system: typing.Optional[AsyncSystemClient] = None
        self._virtual_pa_library: typing.Optional[AsyncVirtualPaLibraryClient] = None
        self._runs: typing.Optional[AsyncRunsClient] = None
        self._events: typing.Optional[AsyncEventsClient] = None
        self._session: typing.Optional[AsyncSessionClient] = None
        self._settings: typing.Optional[AsyncSettingsClient] = None
        self._signal_analyzer: typing.Optional[AsyncSignalAnalyzerClient] = None
        self._sweeps: typing.Optional[AsyncSweepsClient] = None

    @property
    def adaptation(self):
        if self._adaptation is None:
            from .adaptation.client import AsyncAdaptationClient

            self._adaptation = AsyncAdaptationClient(client_wrapper=self._client_wrapper)
        return self._adaptation

    @property
    def artifacts(self):
        if self._artifacts is None:
            from .artifacts.client import AsyncArtifactsClient

            self._artifacts = AsyncArtifactsClient(client_wrapper=self._client_wrapper)
        return self._artifacts

    @property
    def dataset_research(self):
        if self._dataset_research is None:
            from .dataset_research.client import AsyncDatasetResearchClient

            self._dataset_research = AsyncDatasetResearchClient(client_wrapper=self._client_wrapper)
        return self._dataset_research

    @property
    def datasets(self):
        if self._datasets is None:
            from .datasets.client import AsyncDatasetsClient

            self._datasets = AsyncDatasetsClient(client_wrapper=self._client_wrapper)
        return self._datasets

    @property
    def signal_generator(self):
        if self._signal_generator is None:
            from .signal_generator.client import AsyncSignalGeneratorClient

            self._signal_generator = AsyncSignalGeneratorClient(client_wrapper=self._client_wrapper)
        return self._signal_generator

    @property
    def exports(self):
        if self._exports is None:
            from .exports.client import AsyncExportsClient

            self._exports = AsyncExportsClient(client_wrapper=self._client_wrapper)
        return self._exports

    @property
    def experiments(self):
        if self._experiments is None:
            from .experiments.client import AsyncExperimentsClient

            self._experiments = AsyncExperimentsClient(client_wrapper=self._client_wrapper)
        return self._experiments

    @property
    def publication_figures(self):
        if self._publication_figures is None:
            from .publication_figures.client import AsyncPublicationFiguresClient

            self._publication_figures = AsyncPublicationFiguresClient(client_wrapper=self._client_wrapper)
        return self._publication_figures

    @property
    def results(self):
        if self._results is None:
            from .results.client import AsyncResultsClient

            self._results = AsyncResultsClient(client_wrapper=self._client_wrapper)
        return self._results

    @property
    def hardware_costs(self):
        if self._hardware_costs is None:
            from .hardware_costs.client import AsyncHardwareCostsClient

            self._hardware_costs = AsyncHardwareCostsClient(client_wrapper=self._client_wrapper)
        return self._hardware_costs

    @property
    def measurements(self):
        if self._measurements is None:
            from .measurements.client import AsyncMeasurementsClient

            self._measurements = AsyncMeasurementsClient(client_wrapper=self._client_wrapper)
        return self._measurements

    @property
    def metrics(self):
        if self._metrics is None:
            from .metrics.client import AsyncMetricsClient

            self._metrics = AsyncMetricsClient(client_wrapper=self._client_wrapper)
        return self._metrics

    @property
    def system(self):
        if self._system is None:
            from .system.client import AsyncSystemClient

            self._system = AsyncSystemClient(client_wrapper=self._client_wrapper)
        return self._system

    @property
    def virtual_pa_library(self):
        if self._virtual_pa_library is None:
            from .virtual_pa_library.client import AsyncVirtualPaLibraryClient

            self._virtual_pa_library = AsyncVirtualPaLibraryClient(client_wrapper=self._client_wrapper)
        return self._virtual_pa_library

    @property
    def runs(self):
        if self._runs is None:
            from .runs.client import AsyncRunsClient

            self._runs = AsyncRunsClient(client_wrapper=self._client_wrapper)
        return self._runs

    @property
    def events(self):
        if self._events is None:
            from .events.client import AsyncEventsClient

            self._events = AsyncEventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def session(self):
        if self._session is None:
            from .session.client import AsyncSessionClient

            self._session = AsyncSessionClient(client_wrapper=self._client_wrapper)
        return self._session

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import AsyncSettingsClient

            self._settings = AsyncSettingsClient(client_wrapper=self._client_wrapper)
        return self._settings

    @property
    def signal_analyzer(self):
        if self._signal_analyzer is None:
            from .signal_analyzer.client import AsyncSignalAnalyzerClient

            self._signal_analyzer = AsyncSignalAnalyzerClient(client_wrapper=self._client_wrapper)
        return self._signal_analyzer

    @property
    def sweeps(self):
        if self._sweeps is None:
            from .sweeps.client import AsyncSweepsClient

            self._sweeps = AsyncSweepsClient(client_wrapper=self._client_wrapper)
        return self._sweeps
