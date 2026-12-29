

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .attributes.client import AsyncAttributesClient, AttributesClient
    from .audiences.client import AsyncAudiencesClient, AudiencesClient
    from .campaigns.client import AsyncCampaignsClient, CampaignsClient
    from .change_history.client import AsyncChangeHistoryClient, ChangeHistoryClient
    from .environments.client import AsyncEnvironmentsClient, EnvironmentsClient
    from .events.client import AsyncEventsClient, EventsClient
    from .experiments.client import AsyncExperimentsClient, ExperimentsClient
    from .export_credentials.client import AsyncExportCredentialsClient, ExportCredentialsClient
    from .extensions.client import AsyncExtensionsClient, ExtensionsClient
    from .features.client import AsyncFeaturesClient, FeaturesClient
    from .groups.client import AsyncGroupsClient, GroupsClient
    from .impressions_usage.client import AsyncImpressionsUsageClient, ImpressionsUsageClient
    from .list_attributes.client import AsyncListAttributesClient, ListAttributesClient
    from .pages.client import AsyncPagesClient, PagesClient
    from .plan.client import AsyncPlanClient, PlanClient
    from .projects.client import AsyncProjectsClient, ProjectsClient
    from .recommendations.client import AsyncRecommendationsClient, RecommendationsClient
    from .sections.client import AsyncSectionsClient, SectionsClient
    from .subject_access_requests.client import AsyncSubjectAccessRequestsClient, SubjectAccessRequestsClient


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
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
        self._attributes: typing.Optional[AttributesClient] = None
        self._audiences: typing.Optional[AudiencesClient] = None
        self._impressions_usage: typing.Optional[ImpressionsUsageClient] = None
        self._campaigns: typing.Optional[CampaignsClient] = None
        self._change_history: typing.Optional[ChangeHistoryClient] = None
        self._environments: typing.Optional[EnvironmentsClient] = None
        self._events: typing.Optional[EventsClient] = None
        self._experiments: typing.Optional[ExperimentsClient] = None
        self._sections: typing.Optional[SectionsClient] = None
        self._export_credentials: typing.Optional[ExportCredentialsClient] = None
        self._extensions: typing.Optional[ExtensionsClient] = None
        self._features: typing.Optional[FeaturesClient] = None
        self._groups: typing.Optional[GroupsClient] = None
        self._list_attributes: typing.Optional[ListAttributesClient] = None
        self._pages: typing.Optional[PagesClient] = None
        self._plan: typing.Optional[PlanClient] = None
        self._projects: typing.Optional[ProjectsClient] = None
        self._recommendations: typing.Optional[RecommendationsClient] = None
        self._subject_access_requests: typing.Optional[SubjectAccessRequestsClient] = None

    @property
    def attributes(self):
        if self._attributes is None:
            from .attributes.client import AttributesClient

            self._attributes = AttributesClient(client_wrapper=self._client_wrapper)
        return self._attributes

    @property
    def audiences(self):
        if self._audiences is None:
            from .audiences.client import AudiencesClient

            self._audiences = AudiencesClient(client_wrapper=self._client_wrapper)
        return self._audiences

    @property
    def impressions_usage(self):
        if self._impressions_usage is None:
            from .impressions_usage.client import ImpressionsUsageClient

            self._impressions_usage = ImpressionsUsageClient(client_wrapper=self._client_wrapper)
        return self._impressions_usage

    @property
    def campaigns(self):
        if self._campaigns is None:
            from .campaigns.client import CampaignsClient

            self._campaigns = CampaignsClient(client_wrapper=self._client_wrapper)
        return self._campaigns

    @property
    def change_history(self):
        if self._change_history is None:
            from .change_history.client import ChangeHistoryClient

            self._change_history = ChangeHistoryClient(client_wrapper=self._client_wrapper)
        return self._change_history

    @property
    def environments(self):
        if self._environments is None:
            from .environments.client import EnvironmentsClient

            self._environments = EnvironmentsClient(client_wrapper=self._client_wrapper)
        return self._environments

    @property
    def events(self):
        if self._events is None:
            from .events.client import EventsClient

            self._events = EventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def experiments(self):
        if self._experiments is None:
            from .experiments.client import ExperimentsClient

            self._experiments = ExperimentsClient(client_wrapper=self._client_wrapper)
        return self._experiments

    @property
    def sections(self):
        if self._sections is None:
            from .sections.client import SectionsClient

            self._sections = SectionsClient(client_wrapper=self._client_wrapper)
        return self._sections

    @property
    def export_credentials(self):
        if self._export_credentials is None:
            from .export_credentials.client import ExportCredentialsClient

            self._export_credentials = ExportCredentialsClient(client_wrapper=self._client_wrapper)
        return self._export_credentials

    @property
    def extensions(self):
        if self._extensions is None:
            from .extensions.client import ExtensionsClient

            self._extensions = ExtensionsClient(client_wrapper=self._client_wrapper)
        return self._extensions

    @property
    def features(self):
        if self._features is None:
            from .features.client import FeaturesClient

            self._features = FeaturesClient(client_wrapper=self._client_wrapper)
        return self._features

    @property
    def groups(self):
        if self._groups is None:
            from .groups.client import GroupsClient

            self._groups = GroupsClient(client_wrapper=self._client_wrapper)
        return self._groups

    @property
    def list_attributes(self):
        if self._list_attributes is None:
            from .list_attributes.client import ListAttributesClient

            self._list_attributes = ListAttributesClient(client_wrapper=self._client_wrapper)
        return self._list_attributes

    @property
    def pages(self):
        if self._pages is None:
            from .pages.client import PagesClient

            self._pages = PagesClient(client_wrapper=self._client_wrapper)
        return self._pages

    @property
    def plan(self):
        if self._plan is None:
            from .plan.client import PlanClient

            self._plan = PlanClient(client_wrapper=self._client_wrapper)
        return self._plan

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import ProjectsClient

            self._projects = ProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def recommendations(self):
        if self._recommendations is None:
            from .recommendations.client import RecommendationsClient

            self._recommendations = RecommendationsClient(client_wrapper=self._client_wrapper)
        return self._recommendations

    @property
    def subject_access_requests(self):
        if self._subject_access_requests is None:
            from .subject_access_requests.client import SubjectAccessRequestsClient

            self._subject_access_requests = SubjectAccessRequestsClient(client_wrapper=self._client_wrapper)
        return self._subject_access_requests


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
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
        self._attributes: typing.Optional[AsyncAttributesClient] = None
        self._audiences: typing.Optional[AsyncAudiencesClient] = None
        self._impressions_usage: typing.Optional[AsyncImpressionsUsageClient] = None
        self._campaigns: typing.Optional[AsyncCampaignsClient] = None
        self._change_history: typing.Optional[AsyncChangeHistoryClient] = None
        self._environments: typing.Optional[AsyncEnvironmentsClient] = None
        self._events: typing.Optional[AsyncEventsClient] = None
        self._experiments: typing.Optional[AsyncExperimentsClient] = None
        self._sections: typing.Optional[AsyncSectionsClient] = None
        self._export_credentials: typing.Optional[AsyncExportCredentialsClient] = None
        self._extensions: typing.Optional[AsyncExtensionsClient] = None
        self._features: typing.Optional[AsyncFeaturesClient] = None
        self._groups: typing.Optional[AsyncGroupsClient] = None
        self._list_attributes: typing.Optional[AsyncListAttributesClient] = None
        self._pages: typing.Optional[AsyncPagesClient] = None
        self._plan: typing.Optional[AsyncPlanClient] = None
        self._projects: typing.Optional[AsyncProjectsClient] = None
        self._recommendations: typing.Optional[AsyncRecommendationsClient] = None
        self._subject_access_requests: typing.Optional[AsyncSubjectAccessRequestsClient] = None

    @property
    def attributes(self):
        if self._attributes is None:
            from .attributes.client import AsyncAttributesClient

            self._attributes = AsyncAttributesClient(client_wrapper=self._client_wrapper)
        return self._attributes

    @property
    def audiences(self):
        if self._audiences is None:
            from .audiences.client import AsyncAudiencesClient

            self._audiences = AsyncAudiencesClient(client_wrapper=self._client_wrapper)
        return self._audiences

    @property
    def impressions_usage(self):
        if self._impressions_usage is None:
            from .impressions_usage.client import AsyncImpressionsUsageClient

            self._impressions_usage = AsyncImpressionsUsageClient(client_wrapper=self._client_wrapper)
        return self._impressions_usage

    @property
    def campaigns(self):
        if self._campaigns is None:
            from .campaigns.client import AsyncCampaignsClient

            self._campaigns = AsyncCampaignsClient(client_wrapper=self._client_wrapper)
        return self._campaigns

    @property
    def change_history(self):
        if self._change_history is None:
            from .change_history.client import AsyncChangeHistoryClient

            self._change_history = AsyncChangeHistoryClient(client_wrapper=self._client_wrapper)
        return self._change_history

    @property
    def environments(self):
        if self._environments is None:
            from .environments.client import AsyncEnvironmentsClient

            self._environments = AsyncEnvironmentsClient(client_wrapper=self._client_wrapper)
        return self._environments

    @property
    def events(self):
        if self._events is None:
            from .events.client import AsyncEventsClient

            self._events = AsyncEventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def experiments(self):
        if self._experiments is None:
            from .experiments.client import AsyncExperimentsClient

            self._experiments = AsyncExperimentsClient(client_wrapper=self._client_wrapper)
        return self._experiments

    @property
    def sections(self):
        if self._sections is None:
            from .sections.client import AsyncSectionsClient

            self._sections = AsyncSectionsClient(client_wrapper=self._client_wrapper)
        return self._sections

    @property
    def export_credentials(self):
        if self._export_credentials is None:
            from .export_credentials.client import AsyncExportCredentialsClient

            self._export_credentials = AsyncExportCredentialsClient(client_wrapper=self._client_wrapper)
        return self._export_credentials

    @property
    def extensions(self):
        if self._extensions is None:
            from .extensions.client import AsyncExtensionsClient

            self._extensions = AsyncExtensionsClient(client_wrapper=self._client_wrapper)
        return self._extensions

    @property
    def features(self):
        if self._features is None:
            from .features.client import AsyncFeaturesClient

            self._features = AsyncFeaturesClient(client_wrapper=self._client_wrapper)
        return self._features

    @property
    def groups(self):
        if self._groups is None:
            from .groups.client import AsyncGroupsClient

            self._groups = AsyncGroupsClient(client_wrapper=self._client_wrapper)
        return self._groups

    @property
    def list_attributes(self):
        if self._list_attributes is None:
            from .list_attributes.client import AsyncListAttributesClient

            self._list_attributes = AsyncListAttributesClient(client_wrapper=self._client_wrapper)
        return self._list_attributes

    @property
    def pages(self):
        if self._pages is None:
            from .pages.client import AsyncPagesClient

            self._pages = AsyncPagesClient(client_wrapper=self._client_wrapper)
        return self._pages

    @property
    def plan(self):
        if self._plan is None:
            from .plan.client import AsyncPlanClient

            self._plan = AsyncPlanClient(client_wrapper=self._client_wrapper)
        return self._plan

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import AsyncProjectsClient

            self._projects = AsyncProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def recommendations(self):
        if self._recommendations is None:
            from .recommendations.client import AsyncRecommendationsClient

            self._recommendations = AsyncRecommendationsClient(client_wrapper=self._client_wrapper)
        return self._recommendations

    @property
    def subject_access_requests(self):
        if self._subject_access_requests is None:
            from .subject_access_requests.client import AsyncSubjectAccessRequestsClient

            self._subject_access_requests = AsyncSubjectAccessRequestsClient(client_wrapper=self._client_wrapper)
        return self._subject_access_requests


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
