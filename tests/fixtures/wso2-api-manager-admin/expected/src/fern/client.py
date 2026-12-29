

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .advanced_policies.client import AdvancedPoliciesClient, AsyncAdvancedPoliciesClient
    from .api_collection.client import ApiCollectionClient, AsyncApiCollectionClient
    from .application_policies.client import ApplicationPoliciesClient, AsyncApplicationPoliciesClient
    from .blacklist.client import AsyncBlacklistClient, BlacklistClient
    from .custom_rules.client import AsyncCustomRulesClient, CustomRulesClient
    from .mediation_individual.client import AsyncMediationIndividualClient, MediationIndividualClient
    from .mediation_policy.client import AsyncMediationPolicyClient, MediationPolicyClient
    from .subscription_policies.client import AsyncSubscriptionPoliciesClient, SubscriptionPoliciesClient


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

    client = FernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
        self._api_collection: typing.Optional[ApiCollectionClient] = None
        self._mediation_policy: typing.Optional[MediationPolicyClient] = None
        self._mediation_individual: typing.Optional[MediationIndividualClient] = None
        self._blacklist: typing.Optional[BlacklistClient] = None
        self._advanced_policies: typing.Optional[AdvancedPoliciesClient] = None
        self._application_policies: typing.Optional[ApplicationPoliciesClient] = None
        self._custom_rules: typing.Optional[CustomRulesClient] = None
        self._subscription_policies: typing.Optional[SubscriptionPoliciesClient] = None

    @property
    def api_collection(self):
        if self._api_collection is None:
            from .api_collection.client import ApiCollectionClient

            self._api_collection = ApiCollectionClient(client_wrapper=self._client_wrapper)
        return self._api_collection

    @property
    def mediation_policy(self):
        if self._mediation_policy is None:
            from .mediation_policy.client import MediationPolicyClient

            self._mediation_policy = MediationPolicyClient(client_wrapper=self._client_wrapper)
        return self._mediation_policy

    @property
    def mediation_individual(self):
        if self._mediation_individual is None:
            from .mediation_individual.client import MediationIndividualClient

            self._mediation_individual = MediationIndividualClient(client_wrapper=self._client_wrapper)
        return self._mediation_individual

    @property
    def blacklist(self):
        if self._blacklist is None:
            from .blacklist.client import BlacklistClient

            self._blacklist = BlacklistClient(client_wrapper=self._client_wrapper)
        return self._blacklist

    @property
    def advanced_policies(self):
        if self._advanced_policies is None:
            from .advanced_policies.client import AdvancedPoliciesClient

            self._advanced_policies = AdvancedPoliciesClient(client_wrapper=self._client_wrapper)
        return self._advanced_policies

    @property
    def application_policies(self):
        if self._application_policies is None:
            from .application_policies.client import ApplicationPoliciesClient

            self._application_policies = ApplicationPoliciesClient(client_wrapper=self._client_wrapper)
        return self._application_policies

    @property
    def custom_rules(self):
        if self._custom_rules is None:
            from .custom_rules.client import CustomRulesClient

            self._custom_rules = CustomRulesClient(client_wrapper=self._client_wrapper)
        return self._custom_rules

    @property
    def subscription_policies(self):
        if self._subscription_policies is None:
            from .subscription_policies.client import SubscriptionPoliciesClient

            self._subscription_policies = SubscriptionPoliciesClient(client_wrapper=self._client_wrapper)
        return self._subscription_policies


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

    client = AsyncFernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
            base_url=_get_base_url(base_url=base_url, environment=environment),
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
        self._api_collection: typing.Optional[AsyncApiCollectionClient] = None
        self._mediation_policy: typing.Optional[AsyncMediationPolicyClient] = None
        self._mediation_individual: typing.Optional[AsyncMediationIndividualClient] = None
        self._blacklist: typing.Optional[AsyncBlacklistClient] = None
        self._advanced_policies: typing.Optional[AsyncAdvancedPoliciesClient] = None
        self._application_policies: typing.Optional[AsyncApplicationPoliciesClient] = None
        self._custom_rules: typing.Optional[AsyncCustomRulesClient] = None
        self._subscription_policies: typing.Optional[AsyncSubscriptionPoliciesClient] = None

    @property
    def api_collection(self):
        if self._api_collection is None:
            from .api_collection.client import AsyncApiCollectionClient

            self._api_collection = AsyncApiCollectionClient(client_wrapper=self._client_wrapper)
        return self._api_collection

    @property
    def mediation_policy(self):
        if self._mediation_policy is None:
            from .mediation_policy.client import AsyncMediationPolicyClient

            self._mediation_policy = AsyncMediationPolicyClient(client_wrapper=self._client_wrapper)
        return self._mediation_policy

    @property
    def mediation_individual(self):
        if self._mediation_individual is None:
            from .mediation_individual.client import AsyncMediationIndividualClient

            self._mediation_individual = AsyncMediationIndividualClient(client_wrapper=self._client_wrapper)
        return self._mediation_individual

    @property
    def blacklist(self):
        if self._blacklist is None:
            from .blacklist.client import AsyncBlacklistClient

            self._blacklist = AsyncBlacklistClient(client_wrapper=self._client_wrapper)
        return self._blacklist

    @property
    def advanced_policies(self):
        if self._advanced_policies is None:
            from .advanced_policies.client import AsyncAdvancedPoliciesClient

            self._advanced_policies = AsyncAdvancedPoliciesClient(client_wrapper=self._client_wrapper)
        return self._advanced_policies

    @property
    def application_policies(self):
        if self._application_policies is None:
            from .application_policies.client import AsyncApplicationPoliciesClient

            self._application_policies = AsyncApplicationPoliciesClient(client_wrapper=self._client_wrapper)
        return self._application_policies

    @property
    def custom_rules(self):
        if self._custom_rules is None:
            from .custom_rules.client import AsyncCustomRulesClient

            self._custom_rules = AsyncCustomRulesClient(client_wrapper=self._client_wrapper)
        return self._custom_rules

    @property
    def subscription_policies(self):
        if self._subscription_policies is None:
            from .subscription_policies.client import AsyncSubscriptionPoliciesClient

            self._subscription_policies = AsyncSubscriptionPoliciesClient(client_wrapper=self._client_wrapper)
        return self._subscription_policies


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
