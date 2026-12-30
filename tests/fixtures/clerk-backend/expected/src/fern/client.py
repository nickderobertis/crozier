

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .actor_tokens.client import ActorTokensClient, AsyncActorTokensClient
    from .allow_list_block_list.client import AllowListBlockListClient, AsyncAllowListBlockListClient
    from .beta_features.client import AsyncBetaFeaturesClient, BetaFeaturesClient
    from .clients.client import AsyncClientsClient, ClientsClient
    from .domains.client import AsyncDomainsClient, DomainsClient
    from .email_addresses.client import AsyncEmailAddressesClient, EmailAddressesClient
    from .email_sms_templates.client import AsyncEmailSmsTemplatesClient, EmailSmsTemplatesClient
    from .instance_settings.client import AsyncInstanceSettingsClient, InstanceSettingsClient
    from .invitations.client import AsyncInvitationsClient, InvitationsClient
    from .jwks.client import AsyncJwksClient, JwksClient
    from .jwt_templates.client import AsyncJwtTemplatesClient, JwtTemplatesClient
    from .miscellaneous.client import AsyncMiscellaneousClient, MiscellaneousClient
    from .o_auth_applications.client import AsyncOAuthApplicationsClient, OAuthApplicationsClient
    from .organization_invitations.client import AsyncOrganizationInvitationsClient, OrganizationInvitationsClient
    from .organization_memberships.client import AsyncOrganizationMembershipsClient, OrganizationMembershipsClient
    from .organizations.client import AsyncOrganizationsClient, OrganizationsClient
    from .phone_numbers.client import AsyncPhoneNumbersClient, PhoneNumbersClient
    from .proxy_checks.client import AsyncProxyChecksClient, ProxyChecksClient
    from .redirect_ur_ls.client import AsyncRedirectUrLsClient, RedirectUrLsClient
    from .saml_connections.client import AsyncSamlConnectionsClient, SamlConnectionsClient
    from .sessions.client import AsyncSessionsClient, SessionsClient
    from .sign_in_tokens.client import AsyncSignInTokensClient, SignInTokensClient
    from .sign_ups.client import AsyncSignUpsClient, SignUpsClient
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
        self._miscellaneous: typing.Optional[MiscellaneousClient] = None
        self._jwks: typing.Optional[JwksClient] = None
        self._clients: typing.Optional[ClientsClient] = None
        self._email_addresses: typing.Optional[EmailAddressesClient] = None
        self._phone_numbers: typing.Optional[PhoneNumbersClient] = None
        self._sessions: typing.Optional[SessionsClient] = None
        self._email_sms_templates: typing.Optional[EmailSmsTemplatesClient] = None
        self._users: typing.Optional[UsersClient] = None
        self._invitations: typing.Optional[InvitationsClient] = None
        self._allow_list_block_list: typing.Optional[AllowListBlockListClient] = None
        self._beta_features: typing.Optional[BetaFeaturesClient] = None
        self._actor_tokens: typing.Optional[ActorTokensClient] = None
        self._domains: typing.Optional[DomainsClient] = None
        self._instance_settings: typing.Optional[InstanceSettingsClient] = None
        self._webhooks: typing.Optional[WebhooksClient] = None
        self._jwt_templates: typing.Optional[JwtTemplatesClient] = None
        self._organizations: typing.Optional[OrganizationsClient] = None
        self._organization_invitations: typing.Optional[OrganizationInvitationsClient] = None
        self._organization_memberships: typing.Optional[OrganizationMembershipsClient] = None
        self._proxy_checks: typing.Optional[ProxyChecksClient] = None
        self._redirect_ur_ls: typing.Optional[RedirectUrLsClient] = None
        self._sign_in_tokens: typing.Optional[SignInTokensClient] = None
        self._sign_ups: typing.Optional[SignUpsClient] = None
        self._o_auth_applications: typing.Optional[OAuthApplicationsClient] = None
        self._saml_connections: typing.Optional[SamlConnectionsClient] = None

    @property
    def miscellaneous(self):
        if self._miscellaneous is None:
            from .miscellaneous.client import MiscellaneousClient

            self._miscellaneous = MiscellaneousClient(client_wrapper=self._client_wrapper)
        return self._miscellaneous

    @property
    def jwks(self):
        if self._jwks is None:
            from .jwks.client import JwksClient

            self._jwks = JwksClient(client_wrapper=self._client_wrapper)
        return self._jwks

    @property
    def clients(self):
        if self._clients is None:
            from .clients.client import ClientsClient

            self._clients = ClientsClient(client_wrapper=self._client_wrapper)
        return self._clients

    @property
    def email_addresses(self):
        if self._email_addresses is None:
            from .email_addresses.client import EmailAddressesClient

            self._email_addresses = EmailAddressesClient(client_wrapper=self._client_wrapper)
        return self._email_addresses

    @property
    def phone_numbers(self):
        if self._phone_numbers is None:
            from .phone_numbers.client import PhoneNumbersClient

            self._phone_numbers = PhoneNumbersClient(client_wrapper=self._client_wrapper)
        return self._phone_numbers

    @property
    def sessions(self):
        if self._sessions is None:
            from .sessions.client import SessionsClient

            self._sessions = SessionsClient(client_wrapper=self._client_wrapper)
        return self._sessions

    @property
    def email_sms_templates(self):
        if self._email_sms_templates is None:
            from .email_sms_templates.client import EmailSmsTemplatesClient

            self._email_sms_templates = EmailSmsTemplatesClient(client_wrapper=self._client_wrapper)
        return self._email_sms_templates

    @property
    def users(self):
        if self._users is None:
            from .users.client import UsersClient

            self._users = UsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def invitations(self):
        if self._invitations is None:
            from .invitations.client import InvitationsClient

            self._invitations = InvitationsClient(client_wrapper=self._client_wrapper)
        return self._invitations

    @property
    def allow_list_block_list(self):
        if self._allow_list_block_list is None:
            from .allow_list_block_list.client import AllowListBlockListClient

            self._allow_list_block_list = AllowListBlockListClient(client_wrapper=self._client_wrapper)
        return self._allow_list_block_list

    @property
    def beta_features(self):
        if self._beta_features is None:
            from .beta_features.client import BetaFeaturesClient

            self._beta_features = BetaFeaturesClient(client_wrapper=self._client_wrapper)
        return self._beta_features

    @property
    def actor_tokens(self):
        if self._actor_tokens is None:
            from .actor_tokens.client import ActorTokensClient

            self._actor_tokens = ActorTokensClient(client_wrapper=self._client_wrapper)
        return self._actor_tokens

    @property
    def domains(self):
        if self._domains is None:
            from .domains.client import DomainsClient

            self._domains = DomainsClient(client_wrapper=self._client_wrapper)
        return self._domains

    @property
    def instance_settings(self):
        if self._instance_settings is None:
            from .instance_settings.client import InstanceSettingsClient

            self._instance_settings = InstanceSettingsClient(client_wrapper=self._client_wrapper)
        return self._instance_settings

    @property
    def webhooks(self):
        if self._webhooks is None:
            from .webhooks.client import WebhooksClient

            self._webhooks = WebhooksClient(client_wrapper=self._client_wrapper)
        return self._webhooks

    @property
    def jwt_templates(self):
        if self._jwt_templates is None:
            from .jwt_templates.client import JwtTemplatesClient

            self._jwt_templates = JwtTemplatesClient(client_wrapper=self._client_wrapper)
        return self._jwt_templates

    @property
    def organizations(self):
        if self._organizations is None:
            from .organizations.client import OrganizationsClient

            self._organizations = OrganizationsClient(client_wrapper=self._client_wrapper)
        return self._organizations

    @property
    def organization_invitations(self):
        if self._organization_invitations is None:
            from .organization_invitations.client import OrganizationInvitationsClient

            self._organization_invitations = OrganizationInvitationsClient(client_wrapper=self._client_wrapper)
        return self._organization_invitations

    @property
    def organization_memberships(self):
        if self._organization_memberships is None:
            from .organization_memberships.client import OrganizationMembershipsClient

            self._organization_memberships = OrganizationMembershipsClient(client_wrapper=self._client_wrapper)
        return self._organization_memberships

    @property
    def proxy_checks(self):
        if self._proxy_checks is None:
            from .proxy_checks.client import ProxyChecksClient

            self._proxy_checks = ProxyChecksClient(client_wrapper=self._client_wrapper)
        return self._proxy_checks

    @property
    def redirect_ur_ls(self):
        if self._redirect_ur_ls is None:
            from .redirect_ur_ls.client import RedirectUrLsClient

            self._redirect_ur_ls = RedirectUrLsClient(client_wrapper=self._client_wrapper)
        return self._redirect_ur_ls

    @property
    def sign_in_tokens(self):
        if self._sign_in_tokens is None:
            from .sign_in_tokens.client import SignInTokensClient

            self._sign_in_tokens = SignInTokensClient(client_wrapper=self._client_wrapper)
        return self._sign_in_tokens

    @property
    def sign_ups(self):
        if self._sign_ups is None:
            from .sign_ups.client import SignUpsClient

            self._sign_ups = SignUpsClient(client_wrapper=self._client_wrapper)
        return self._sign_ups

    @property
    def o_auth_applications(self):
        if self._o_auth_applications is None:
            from .o_auth_applications.client import OAuthApplicationsClient

            self._o_auth_applications = OAuthApplicationsClient(client_wrapper=self._client_wrapper)
        return self._o_auth_applications

    @property
    def saml_connections(self):
        if self._saml_connections is None:
            from .saml_connections.client import SamlConnectionsClient

            self._saml_connections = SamlConnectionsClient(client_wrapper=self._client_wrapper)
        return self._saml_connections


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
        self._miscellaneous: typing.Optional[AsyncMiscellaneousClient] = None
        self._jwks: typing.Optional[AsyncJwksClient] = None
        self._clients: typing.Optional[AsyncClientsClient] = None
        self._email_addresses: typing.Optional[AsyncEmailAddressesClient] = None
        self._phone_numbers: typing.Optional[AsyncPhoneNumbersClient] = None
        self._sessions: typing.Optional[AsyncSessionsClient] = None
        self._email_sms_templates: typing.Optional[AsyncEmailSmsTemplatesClient] = None
        self._users: typing.Optional[AsyncUsersClient] = None
        self._invitations: typing.Optional[AsyncInvitationsClient] = None
        self._allow_list_block_list: typing.Optional[AsyncAllowListBlockListClient] = None
        self._beta_features: typing.Optional[AsyncBetaFeaturesClient] = None
        self._actor_tokens: typing.Optional[AsyncActorTokensClient] = None
        self._domains: typing.Optional[AsyncDomainsClient] = None
        self._instance_settings: typing.Optional[AsyncInstanceSettingsClient] = None
        self._webhooks: typing.Optional[AsyncWebhooksClient] = None
        self._jwt_templates: typing.Optional[AsyncJwtTemplatesClient] = None
        self._organizations: typing.Optional[AsyncOrganizationsClient] = None
        self._organization_invitations: typing.Optional[AsyncOrganizationInvitationsClient] = None
        self._organization_memberships: typing.Optional[AsyncOrganizationMembershipsClient] = None
        self._proxy_checks: typing.Optional[AsyncProxyChecksClient] = None
        self._redirect_ur_ls: typing.Optional[AsyncRedirectUrLsClient] = None
        self._sign_in_tokens: typing.Optional[AsyncSignInTokensClient] = None
        self._sign_ups: typing.Optional[AsyncSignUpsClient] = None
        self._o_auth_applications: typing.Optional[AsyncOAuthApplicationsClient] = None
        self._saml_connections: typing.Optional[AsyncSamlConnectionsClient] = None

    @property
    def miscellaneous(self):
        if self._miscellaneous is None:
            from .miscellaneous.client import AsyncMiscellaneousClient

            self._miscellaneous = AsyncMiscellaneousClient(client_wrapper=self._client_wrapper)
        return self._miscellaneous

    @property
    def jwks(self):
        if self._jwks is None:
            from .jwks.client import AsyncJwksClient

            self._jwks = AsyncJwksClient(client_wrapper=self._client_wrapper)
        return self._jwks

    @property
    def clients(self):
        if self._clients is None:
            from .clients.client import AsyncClientsClient

            self._clients = AsyncClientsClient(client_wrapper=self._client_wrapper)
        return self._clients

    @property
    def email_addresses(self):
        if self._email_addresses is None:
            from .email_addresses.client import AsyncEmailAddressesClient

            self._email_addresses = AsyncEmailAddressesClient(client_wrapper=self._client_wrapper)
        return self._email_addresses

    @property
    def phone_numbers(self):
        if self._phone_numbers is None:
            from .phone_numbers.client import AsyncPhoneNumbersClient

            self._phone_numbers = AsyncPhoneNumbersClient(client_wrapper=self._client_wrapper)
        return self._phone_numbers

    @property
    def sessions(self):
        if self._sessions is None:
            from .sessions.client import AsyncSessionsClient

            self._sessions = AsyncSessionsClient(client_wrapper=self._client_wrapper)
        return self._sessions

    @property
    def email_sms_templates(self):
        if self._email_sms_templates is None:
            from .email_sms_templates.client import AsyncEmailSmsTemplatesClient

            self._email_sms_templates = AsyncEmailSmsTemplatesClient(client_wrapper=self._client_wrapper)
        return self._email_sms_templates

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def invitations(self):
        if self._invitations is None:
            from .invitations.client import AsyncInvitationsClient

            self._invitations = AsyncInvitationsClient(client_wrapper=self._client_wrapper)
        return self._invitations

    @property
    def allow_list_block_list(self):
        if self._allow_list_block_list is None:
            from .allow_list_block_list.client import AsyncAllowListBlockListClient

            self._allow_list_block_list = AsyncAllowListBlockListClient(client_wrapper=self._client_wrapper)
        return self._allow_list_block_list

    @property
    def beta_features(self):
        if self._beta_features is None:
            from .beta_features.client import AsyncBetaFeaturesClient

            self._beta_features = AsyncBetaFeaturesClient(client_wrapper=self._client_wrapper)
        return self._beta_features

    @property
    def actor_tokens(self):
        if self._actor_tokens is None:
            from .actor_tokens.client import AsyncActorTokensClient

            self._actor_tokens = AsyncActorTokensClient(client_wrapper=self._client_wrapper)
        return self._actor_tokens

    @property
    def domains(self):
        if self._domains is None:
            from .domains.client import AsyncDomainsClient

            self._domains = AsyncDomainsClient(client_wrapper=self._client_wrapper)
        return self._domains

    @property
    def instance_settings(self):
        if self._instance_settings is None:
            from .instance_settings.client import AsyncInstanceSettingsClient

            self._instance_settings = AsyncInstanceSettingsClient(client_wrapper=self._client_wrapper)
        return self._instance_settings

    @property
    def webhooks(self):
        if self._webhooks is None:
            from .webhooks.client import AsyncWebhooksClient

            self._webhooks = AsyncWebhooksClient(client_wrapper=self._client_wrapper)
        return self._webhooks

    @property
    def jwt_templates(self):
        if self._jwt_templates is None:
            from .jwt_templates.client import AsyncJwtTemplatesClient

            self._jwt_templates = AsyncJwtTemplatesClient(client_wrapper=self._client_wrapper)
        return self._jwt_templates

    @property
    def organizations(self):
        if self._organizations is None:
            from .organizations.client import AsyncOrganizationsClient

            self._organizations = AsyncOrganizationsClient(client_wrapper=self._client_wrapper)
        return self._organizations

    @property
    def organization_invitations(self):
        if self._organization_invitations is None:
            from .organization_invitations.client import AsyncOrganizationInvitationsClient

            self._organization_invitations = AsyncOrganizationInvitationsClient(client_wrapper=self._client_wrapper)
        return self._organization_invitations

    @property
    def organization_memberships(self):
        if self._organization_memberships is None:
            from .organization_memberships.client import AsyncOrganizationMembershipsClient

            self._organization_memberships = AsyncOrganizationMembershipsClient(client_wrapper=self._client_wrapper)
        return self._organization_memberships

    @property
    def proxy_checks(self):
        if self._proxy_checks is None:
            from .proxy_checks.client import AsyncProxyChecksClient

            self._proxy_checks = AsyncProxyChecksClient(client_wrapper=self._client_wrapper)
        return self._proxy_checks

    @property
    def redirect_ur_ls(self):
        if self._redirect_ur_ls is None:
            from .redirect_ur_ls.client import AsyncRedirectUrLsClient

            self._redirect_ur_ls = AsyncRedirectUrLsClient(client_wrapper=self._client_wrapper)
        return self._redirect_ur_ls

    @property
    def sign_in_tokens(self):
        if self._sign_in_tokens is None:
            from .sign_in_tokens.client import AsyncSignInTokensClient

            self._sign_in_tokens = AsyncSignInTokensClient(client_wrapper=self._client_wrapper)
        return self._sign_in_tokens

    @property
    def sign_ups(self):
        if self._sign_ups is None:
            from .sign_ups.client import AsyncSignUpsClient

            self._sign_ups = AsyncSignUpsClient(client_wrapper=self._client_wrapper)
        return self._sign_ups

    @property
    def o_auth_applications(self):
        if self._o_auth_applications is None:
            from .o_auth_applications.client import AsyncOAuthApplicationsClient

            self._o_auth_applications = AsyncOAuthApplicationsClient(client_wrapper=self._client_wrapper)
        return self._o_auth_applications

    @property
    def saml_connections(self):
        if self._saml_connections is None:
            from .saml_connections.client import AsyncSamlConnectionsClient

            self._saml_connections = AsyncSamlConnectionsClient(client_wrapper=self._client_wrapper)
        return self._saml_connections


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
