

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .ap_is.client import ApIsClient, AsyncApIsClient
    from .api_categories.client import ApiCategoriesClient, AsyncApiCategoriesClient
    from .api_documents.client import ApiDocumentsClient, AsyncApiDocumentsClient
    from .api_keys.client import ApiKeysClient, AsyncApiKeysClient
    from .api_monetization.client import ApiMonetizationClient, AsyncApiMonetizationClient
    from .application_keys.client import ApplicationKeysClient, AsyncApplicationKeysClient
    from .application_tokens.client import ApplicationTokensClient, AsyncApplicationTokensClient
    from .applications.client import ApplicationsClient, AsyncApplicationsClient
    from .comments.client import AsyncCommentsClient, CommentsClient
    from .graph_ql_policies.client import AsyncGraphQlPoliciesClient, GraphQlPoliciesClient
    from .import_export.client import AsyncImportExportClient, ImportExportClient
    from .key_managers.client import AsyncKeyManagersClient, KeyManagersClient
    from .ratings.client import AsyncRatingsClient, RatingsClient
    from .recommendations.client import AsyncRecommendationsClient, RecommendationsClient
    from .sd_ks.client import AsyncSdKsClient, SdKsClient
    from .settings.client import AsyncSettingsClient, SettingsClient
    from .subscriptions.client import AsyncSubscriptionsClient, SubscriptionsClient
    from .tags.client import AsyncTagsClient, TagsClient
    from .tenants.client import AsyncTenantsClient, TenantsClient
    from .throttling_policies.client import AsyncThrottlingPoliciesClient, ThrottlingPoliciesClient
    from .topics.client import AsyncTopicsClient, TopicsClient
    from .unified_search.client import AsyncUnifiedSearchClient, UnifiedSearchClient
    from .users.client import AsyncUsersClient, UsersClient
    from .webhooks.client import AsyncWebhooksClient, WebhooksClient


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
        self._ap_is: typing.Optional[ApIsClient] = None
        self._sd_ks: typing.Optional[SdKsClient] = None
        self._api_documents: typing.Optional[ApiDocumentsClient] = None
        self._ratings: typing.Optional[RatingsClient] = None
        self._comments: typing.Optional[CommentsClient] = None
        self._topics: typing.Optional[TopicsClient] = None
        self._applications: typing.Optional[ApplicationsClient] = None
        self._application_keys: typing.Optional[ApplicationKeysClient] = None
        self._application_tokens: typing.Optional[ApplicationTokensClient] = None
        self._api_keys: typing.Optional[ApiKeysClient] = None
        self._import_export: typing.Optional[ImportExportClient] = None
        self._subscriptions: typing.Optional[SubscriptionsClient] = None
        self._api_monetization: typing.Optional[ApiMonetizationClient] = None
        self._throttling_policies: typing.Optional[ThrottlingPoliciesClient] = None
        self._tags: typing.Optional[TagsClient] = None
        self._unified_search: typing.Optional[UnifiedSearchClient] = None
        self._webhooks: typing.Optional[WebhooksClient] = None
        self._settings: typing.Optional[SettingsClient] = None
        self._tenants: typing.Optional[TenantsClient] = None
        self._recommendations: typing.Optional[RecommendationsClient] = None
        self._api_categories: typing.Optional[ApiCategoriesClient] = None
        self._key_managers: typing.Optional[KeyManagersClient] = None
        self._graph_ql_policies: typing.Optional[GraphQlPoliciesClient] = None
        self._users: typing.Optional[UsersClient] = None

    @property
    def ap_is(self):
        if self._ap_is is None:
            from .ap_is.client import ApIsClient

            self._ap_is = ApIsClient(client_wrapper=self._client_wrapper)
        return self._ap_is

    @property
    def sd_ks(self):
        if self._sd_ks is None:
            from .sd_ks.client import SdKsClient

            self._sd_ks = SdKsClient(client_wrapper=self._client_wrapper)
        return self._sd_ks

    @property
    def api_documents(self):
        if self._api_documents is None:
            from .api_documents.client import ApiDocumentsClient

            self._api_documents = ApiDocumentsClient(client_wrapper=self._client_wrapper)
        return self._api_documents

    @property
    def ratings(self):
        if self._ratings is None:
            from .ratings.client import RatingsClient

            self._ratings = RatingsClient(client_wrapper=self._client_wrapper)
        return self._ratings

    @property
    def comments(self):
        if self._comments is None:
            from .comments.client import CommentsClient

            self._comments = CommentsClient(client_wrapper=self._client_wrapper)
        return self._comments

    @property
    def topics(self):
        if self._topics is None:
            from .topics.client import TopicsClient

            self._topics = TopicsClient(client_wrapper=self._client_wrapper)
        return self._topics

    @property
    def applications(self):
        if self._applications is None:
            from .applications.client import ApplicationsClient

            self._applications = ApplicationsClient(client_wrapper=self._client_wrapper)
        return self._applications

    @property
    def application_keys(self):
        if self._application_keys is None:
            from .application_keys.client import ApplicationKeysClient

            self._application_keys = ApplicationKeysClient(client_wrapper=self._client_wrapper)
        return self._application_keys

    @property
    def application_tokens(self):
        if self._application_tokens is None:
            from .application_tokens.client import ApplicationTokensClient

            self._application_tokens = ApplicationTokensClient(client_wrapper=self._client_wrapper)
        return self._application_tokens

    @property
    def api_keys(self):
        if self._api_keys is None:
            from .api_keys.client import ApiKeysClient

            self._api_keys = ApiKeysClient(client_wrapper=self._client_wrapper)
        return self._api_keys

    @property
    def import_export(self):
        if self._import_export is None:
            from .import_export.client import ImportExportClient

            self._import_export = ImportExportClient(client_wrapper=self._client_wrapper)
        return self._import_export

    @property
    def subscriptions(self):
        if self._subscriptions is None:
            from .subscriptions.client import SubscriptionsClient

            self._subscriptions = SubscriptionsClient(client_wrapper=self._client_wrapper)
        return self._subscriptions

    @property
    def api_monetization(self):
        if self._api_monetization is None:
            from .api_monetization.client import ApiMonetizationClient

            self._api_monetization = ApiMonetizationClient(client_wrapper=self._client_wrapper)
        return self._api_monetization

    @property
    def throttling_policies(self):
        if self._throttling_policies is None:
            from .throttling_policies.client import ThrottlingPoliciesClient

            self._throttling_policies = ThrottlingPoliciesClient(client_wrapper=self._client_wrapper)
        return self._throttling_policies

    @property
    def tags(self):
        if self._tags is None:
            from .tags.client import TagsClient

            self._tags = TagsClient(client_wrapper=self._client_wrapper)
        return self._tags

    @property
    def unified_search(self):
        if self._unified_search is None:
            from .unified_search.client import UnifiedSearchClient

            self._unified_search = UnifiedSearchClient(client_wrapper=self._client_wrapper)
        return self._unified_search

    @property
    def webhooks(self):
        if self._webhooks is None:
            from .webhooks.client import WebhooksClient

            self._webhooks = WebhooksClient(client_wrapper=self._client_wrapper)
        return self._webhooks

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import SettingsClient

            self._settings = SettingsClient(client_wrapper=self._client_wrapper)
        return self._settings

    @property
    def tenants(self):
        if self._tenants is None:
            from .tenants.client import TenantsClient

            self._tenants = TenantsClient(client_wrapper=self._client_wrapper)
        return self._tenants

    @property
    def recommendations(self):
        if self._recommendations is None:
            from .recommendations.client import RecommendationsClient

            self._recommendations = RecommendationsClient(client_wrapper=self._client_wrapper)
        return self._recommendations

    @property
    def api_categories(self):
        if self._api_categories is None:
            from .api_categories.client import ApiCategoriesClient

            self._api_categories = ApiCategoriesClient(client_wrapper=self._client_wrapper)
        return self._api_categories

    @property
    def key_managers(self):
        if self._key_managers is None:
            from .key_managers.client import KeyManagersClient

            self._key_managers = KeyManagersClient(client_wrapper=self._client_wrapper)
        return self._key_managers

    @property
    def graph_ql_policies(self):
        if self._graph_ql_policies is None:
            from .graph_ql_policies.client import GraphQlPoliciesClient

            self._graph_ql_policies = GraphQlPoliciesClient(client_wrapper=self._client_wrapper)
        return self._graph_ql_policies

    @property
    def users(self):
        if self._users is None:
            from .users.client import UsersClient

            self._users = UsersClient(client_wrapper=self._client_wrapper)
        return self._users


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
        self._ap_is: typing.Optional[AsyncApIsClient] = None
        self._sd_ks: typing.Optional[AsyncSdKsClient] = None
        self._api_documents: typing.Optional[AsyncApiDocumentsClient] = None
        self._ratings: typing.Optional[AsyncRatingsClient] = None
        self._comments: typing.Optional[AsyncCommentsClient] = None
        self._topics: typing.Optional[AsyncTopicsClient] = None
        self._applications: typing.Optional[AsyncApplicationsClient] = None
        self._application_keys: typing.Optional[AsyncApplicationKeysClient] = None
        self._application_tokens: typing.Optional[AsyncApplicationTokensClient] = None
        self._api_keys: typing.Optional[AsyncApiKeysClient] = None
        self._import_export: typing.Optional[AsyncImportExportClient] = None
        self._subscriptions: typing.Optional[AsyncSubscriptionsClient] = None
        self._api_monetization: typing.Optional[AsyncApiMonetizationClient] = None
        self._throttling_policies: typing.Optional[AsyncThrottlingPoliciesClient] = None
        self._tags: typing.Optional[AsyncTagsClient] = None
        self._unified_search: typing.Optional[AsyncUnifiedSearchClient] = None
        self._webhooks: typing.Optional[AsyncWebhooksClient] = None
        self._settings: typing.Optional[AsyncSettingsClient] = None
        self._tenants: typing.Optional[AsyncTenantsClient] = None
        self._recommendations: typing.Optional[AsyncRecommendationsClient] = None
        self._api_categories: typing.Optional[AsyncApiCategoriesClient] = None
        self._key_managers: typing.Optional[AsyncKeyManagersClient] = None
        self._graph_ql_policies: typing.Optional[AsyncGraphQlPoliciesClient] = None
        self._users: typing.Optional[AsyncUsersClient] = None

    @property
    def ap_is(self):
        if self._ap_is is None:
            from .ap_is.client import AsyncApIsClient

            self._ap_is = AsyncApIsClient(client_wrapper=self._client_wrapper)
        return self._ap_is

    @property
    def sd_ks(self):
        if self._sd_ks is None:
            from .sd_ks.client import AsyncSdKsClient

            self._sd_ks = AsyncSdKsClient(client_wrapper=self._client_wrapper)
        return self._sd_ks

    @property
    def api_documents(self):
        if self._api_documents is None:
            from .api_documents.client import AsyncApiDocumentsClient

            self._api_documents = AsyncApiDocumentsClient(client_wrapper=self._client_wrapper)
        return self._api_documents

    @property
    def ratings(self):
        if self._ratings is None:
            from .ratings.client import AsyncRatingsClient

            self._ratings = AsyncRatingsClient(client_wrapper=self._client_wrapper)
        return self._ratings

    @property
    def comments(self):
        if self._comments is None:
            from .comments.client import AsyncCommentsClient

            self._comments = AsyncCommentsClient(client_wrapper=self._client_wrapper)
        return self._comments

    @property
    def topics(self):
        if self._topics is None:
            from .topics.client import AsyncTopicsClient

            self._topics = AsyncTopicsClient(client_wrapper=self._client_wrapper)
        return self._topics

    @property
    def applications(self):
        if self._applications is None:
            from .applications.client import AsyncApplicationsClient

            self._applications = AsyncApplicationsClient(client_wrapper=self._client_wrapper)
        return self._applications

    @property
    def application_keys(self):
        if self._application_keys is None:
            from .application_keys.client import AsyncApplicationKeysClient

            self._application_keys = AsyncApplicationKeysClient(client_wrapper=self._client_wrapper)
        return self._application_keys

    @property
    def application_tokens(self):
        if self._application_tokens is None:
            from .application_tokens.client import AsyncApplicationTokensClient

            self._application_tokens = AsyncApplicationTokensClient(client_wrapper=self._client_wrapper)
        return self._application_tokens

    @property
    def api_keys(self):
        if self._api_keys is None:
            from .api_keys.client import AsyncApiKeysClient

            self._api_keys = AsyncApiKeysClient(client_wrapper=self._client_wrapper)
        return self._api_keys

    @property
    def import_export(self):
        if self._import_export is None:
            from .import_export.client import AsyncImportExportClient

            self._import_export = AsyncImportExportClient(client_wrapper=self._client_wrapper)
        return self._import_export

    @property
    def subscriptions(self):
        if self._subscriptions is None:
            from .subscriptions.client import AsyncSubscriptionsClient

            self._subscriptions = AsyncSubscriptionsClient(client_wrapper=self._client_wrapper)
        return self._subscriptions

    @property
    def api_monetization(self):
        if self._api_monetization is None:
            from .api_monetization.client import AsyncApiMonetizationClient

            self._api_monetization = AsyncApiMonetizationClient(client_wrapper=self._client_wrapper)
        return self._api_monetization

    @property
    def throttling_policies(self):
        if self._throttling_policies is None:
            from .throttling_policies.client import AsyncThrottlingPoliciesClient

            self._throttling_policies = AsyncThrottlingPoliciesClient(client_wrapper=self._client_wrapper)
        return self._throttling_policies

    @property
    def tags(self):
        if self._tags is None:
            from .tags.client import AsyncTagsClient

            self._tags = AsyncTagsClient(client_wrapper=self._client_wrapper)
        return self._tags

    @property
    def unified_search(self):
        if self._unified_search is None:
            from .unified_search.client import AsyncUnifiedSearchClient

            self._unified_search = AsyncUnifiedSearchClient(client_wrapper=self._client_wrapper)
        return self._unified_search

    @property
    def webhooks(self):
        if self._webhooks is None:
            from .webhooks.client import AsyncWebhooksClient

            self._webhooks = AsyncWebhooksClient(client_wrapper=self._client_wrapper)
        return self._webhooks

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import AsyncSettingsClient

            self._settings = AsyncSettingsClient(client_wrapper=self._client_wrapper)
        return self._settings

    @property
    def tenants(self):
        if self._tenants is None:
            from .tenants.client import AsyncTenantsClient

            self._tenants = AsyncTenantsClient(client_wrapper=self._client_wrapper)
        return self._tenants

    @property
    def recommendations(self):
        if self._recommendations is None:
            from .recommendations.client import AsyncRecommendationsClient

            self._recommendations = AsyncRecommendationsClient(client_wrapper=self._client_wrapper)
        return self._recommendations

    @property
    def api_categories(self):
        if self._api_categories is None:
            from .api_categories.client import AsyncApiCategoriesClient

            self._api_categories = AsyncApiCategoriesClient(client_wrapper=self._client_wrapper)
        return self._api_categories

    @property
    def key_managers(self):
        if self._key_managers is None:
            from .key_managers.client import AsyncKeyManagersClient

            self._key_managers = AsyncKeyManagersClient(client_wrapper=self._client_wrapper)
        return self._key_managers

    @property
    def graph_ql_policies(self):
        if self._graph_ql_policies is None:
            from .graph_ql_policies.client import AsyncGraphQlPoliciesClient

            self._graph_ql_policies = AsyncGraphQlPoliciesClient(client_wrapper=self._client_wrapper)
        return self._graph_ql_policies

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
