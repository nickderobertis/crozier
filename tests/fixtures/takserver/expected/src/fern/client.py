

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .cert_manager_admin_api.client import AsyncCertManagerAdminApiClient, CertManagerAdminApiClient
    from .cert_manager_api.client import AsyncCertManagerApiClient, CertManagerApiClient
    from .ci_trap_report_api.client import AsyncCiTrapReportApiClient, CiTrapReportApiClient
    from .config_api.client import AsyncConfigApiClient, ConfigApiClient
    from .contact_manager_api.client import AsyncContactManagerApiClient, ContactManagerApiClient
    from .contacts_api.client import AsyncContactsApiClient, ContactsApiClient
    from .cop_view_api.client import AsyncCopViewApiClient, CopViewApiClient
    from .cot_api.client import AsyncCotApiClient, CotApiClient
    from .cot_query_api.client import AsyncCotQueryApiClient, CotQueryApiClient
    from .data_feed_api.client import AsyncDataFeedApiClient, DataFeedApiClient
    from .ex_check_api.client import AsyncExCheckApiClient, ExCheckApiClient
    from .federation_api.client import AsyncFederationApiClient, FederationApiClient
    from .federation_config_api.client import AsyncFederationConfigApiClient, FederationConfigApiClient
    from .file_configuration_api.client import AsyncFileConfigurationApiClient, FileConfigurationApiClient
    from .file_manager_api.client import AsyncFileManagerApiClient, FileManagerApiClient
    from .file_user_account_management_api.client import (
        AsyncFileUserAccountManagementApiClient,
        FileUserAccountManagementApiClient,
    )
    from .groups_api.client import AsyncGroupsApiClient, GroupsApiClient
    from .home_api.client import AsyncHomeApiClient, HomeApiClient
    from .iconset_icon_api.client import AsyncIconsetIconApiClient, IconsetIconApiClient
    from .injection_api.client import AsyncInjectionApiClient, InjectionApiClient
    from .ldap_api.client import AsyncLdapApiClient, LdapApiClient
    from .locate_api.client import AsyncLocateApiClient, LocateApiClient
    from .map_layers_api.client import AsyncMapLayersApiClient, MapLayersApiClient
    from .metadata_api.client import AsyncMetadataApiClient, MetadataApiClient
    from .mission_api.client import AsyncMissionApiClient, MissionApiClient
    from .o_auth_api.client import AsyncOAuthApiClient, OAuthApiClient
    from .plugin_data_api.client import AsyncPluginDataApiClient, PluginDataApiClient
    from .plugin_manager_api.client import AsyncPluginManagerApiClient, PluginManagerApiClient
    from .profile_admin_api.client import AsyncProfileAdminApiClient, ProfileAdminApiClient
    from .profile_api.client import AsyncProfileApiClient, ProfileApiClient
    from .properties_api.client import AsyncPropertiesApiClient, PropertiesApiClient
    from .qo_s_api.client import AsyncQoSApiClient, QoSApiClient
    from .registration_api.client import AsyncRegistrationApiClient, RegistrationApiClient
    from .repeater_api.client import AsyncRepeaterApiClient, RepeaterApiClient
    from .retention_api.client import AsyncRetentionApiClient, RetentionApiClient
    from .security_authentication_api.client import (
        AsyncSecurityAuthenticationApiClient,
        SecurityAuthenticationApiClient,
    )
    from .sequence_api.client import AsyncSequenceApiClient, SequenceApiClient
    from .submission_api.client import AsyncSubmissionApiClient, SubmissionApiClient
    from .subscription_api.client import AsyncSubscriptionApiClient, SubscriptionApiClient
    from .token_api.client import AsyncTokenApiClient, TokenApiClient
    from .uid_search_api.client import AsyncUidSearchApiClient, UidSearchApiClient
    from .vbm_configuration_api.client import AsyncVbmConfigurationApiClient, VbmConfigurationApiClient
    from .version_api.client import AsyncVersionApiClient, VersionApiClient
    from .video_connection_manager_v2.client import AsyncVideoConnectionManagerV2Client, VideoConnectionManagerV2Client
    from .xmpp_api.client import AsyncXmppApiClient, XmppApiClient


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
        self._o_auth_api: typing.Optional[OAuthApiClient] = None
        self._file_user_account_management_api: typing.Optional[FileUserAccountManagementApiClient] = None
        self._xmpp_api: typing.Optional[XmppApiClient] = None
        self._video_connection_manager_v2: typing.Optional[VideoConnectionManagerV2Client] = None
        self._metadata_api: typing.Optional[MetadataApiClient] = None
        self._subscription_api: typing.Optional[SubscriptionApiClient] = None
        self._security_authentication_api: typing.Optional[SecurityAuthenticationApiClient] = None
        self._retention_api: typing.Optional[RetentionApiClient] = None
        self._qo_s_api: typing.Optional[QoSApiClient] = None
        self._properties_api: typing.Optional[PropertiesApiClient] = None
        self._plugin_data_api: typing.Optional[PluginDataApiClient] = None
        self._federation_api: typing.Optional[FederationApiClient] = None
        self._mission_api: typing.Optional[MissionApiClient] = None
        self._map_layers_api: typing.Optional[MapLayersApiClient] = None
        self._submission_api: typing.Optional[SubmissionApiClient] = None
        self._file_manager_api: typing.Optional[FileManagerApiClient] = None
        self._federation_config_api: typing.Optional[FederationConfigApiClient] = None
        self._ex_check_api: typing.Optional[ExCheckApiClient] = None
        self._profile_admin_api: typing.Optional[ProfileAdminApiClient] = None
        self._data_feed_api: typing.Optional[DataFeedApiClient] = None
        self._ci_trap_report_api: typing.Optional[CiTrapReportApiClient] = None
        self._vbm_configuration_api: typing.Optional[VbmConfigurationApiClient] = None
        self._registration_api: typing.Optional[RegistrationApiClient] = None
        self._locate_api: typing.Optional[LocateApiClient] = None
        self._file_configuration_api: typing.Optional[FileConfigurationApiClient] = None
        self._cert_manager_api: typing.Optional[CertManagerApiClient] = None
        self._repeater_api: typing.Optional[RepeaterApiClient] = None
        self._plugin_manager_api: typing.Optional[PluginManagerApiClient] = None
        self._injection_api: typing.Optional[InjectionApiClient] = None
        self._iconset_icon_api: typing.Optional[IconsetIconApiClient] = None
        self._profile_api: typing.Optional[ProfileApiClient] = None
        self._cot_query_api: typing.Optional[CotQueryApiClient] = None
        self._version_api: typing.Optional[VersionApiClient] = None
        self._home_api: typing.Optional[HomeApiClient] = None
        self._groups_api: typing.Optional[GroupsApiClient] = None
        self._uid_search_api: typing.Optional[UidSearchApiClient] = None
        self._token_api: typing.Optional[TokenApiClient] = None
        self._sequence_api: typing.Optional[SequenceApiClient] = None
        self._ldap_api: typing.Optional[LdapApiClient] = None
        self._cot_api: typing.Optional[CotApiClient] = None
        self._cop_view_api: typing.Optional[CopViewApiClient] = None
        self._contacts_api: typing.Optional[ContactsApiClient] = None
        self._config_api: typing.Optional[ConfigApiClient] = None
        self._contact_manager_api: typing.Optional[ContactManagerApiClient] = None
        self._cert_manager_admin_api: typing.Optional[CertManagerAdminApiClient] = None

    @property
    def o_auth_api(self):
        if self._o_auth_api is None:
            from .o_auth_api.client import OAuthApiClient

            self._o_auth_api = OAuthApiClient(client_wrapper=self._client_wrapper)
        return self._o_auth_api

    @property
    def file_user_account_management_api(self):
        if self._file_user_account_management_api is None:
            from .file_user_account_management_api.client import FileUserAccountManagementApiClient

            self._file_user_account_management_api = FileUserAccountManagementApiClient(
                client_wrapper=self._client_wrapper
            )
        return self._file_user_account_management_api

    @property
    def xmpp_api(self):
        if self._xmpp_api is None:
            from .xmpp_api.client import XmppApiClient

            self._xmpp_api = XmppApiClient(client_wrapper=self._client_wrapper)
        return self._xmpp_api

    @property
    def video_connection_manager_v2(self):
        if self._video_connection_manager_v2 is None:
            from .video_connection_manager_v2.client import VideoConnectionManagerV2Client

            self._video_connection_manager_v2 = VideoConnectionManagerV2Client(client_wrapper=self._client_wrapper)
        return self._video_connection_manager_v2

    @property
    def metadata_api(self):
        if self._metadata_api is None:
            from .metadata_api.client import MetadataApiClient

            self._metadata_api = MetadataApiClient(client_wrapper=self._client_wrapper)
        return self._metadata_api

    @property
    def subscription_api(self):
        if self._subscription_api is None:
            from .subscription_api.client import SubscriptionApiClient

            self._subscription_api = SubscriptionApiClient(client_wrapper=self._client_wrapper)
        return self._subscription_api

    @property
    def security_authentication_api(self):
        if self._security_authentication_api is None:
            from .security_authentication_api.client import SecurityAuthenticationApiClient

            self._security_authentication_api = SecurityAuthenticationApiClient(client_wrapper=self._client_wrapper)
        return self._security_authentication_api

    @property
    def retention_api(self):
        if self._retention_api is None:
            from .retention_api.client import RetentionApiClient

            self._retention_api = RetentionApiClient(client_wrapper=self._client_wrapper)
        return self._retention_api

    @property
    def qo_s_api(self):
        if self._qo_s_api is None:
            from .qo_s_api.client import QoSApiClient

            self._qo_s_api = QoSApiClient(client_wrapper=self._client_wrapper)
        return self._qo_s_api

    @property
    def properties_api(self):
        if self._properties_api is None:
            from .properties_api.client import PropertiesApiClient

            self._properties_api = PropertiesApiClient(client_wrapper=self._client_wrapper)
        return self._properties_api

    @property
    def plugin_data_api(self):
        if self._plugin_data_api is None:
            from .plugin_data_api.client import PluginDataApiClient

            self._plugin_data_api = PluginDataApiClient(client_wrapper=self._client_wrapper)
        return self._plugin_data_api

    @property
    def federation_api(self):
        if self._federation_api is None:
            from .federation_api.client import FederationApiClient

            self._federation_api = FederationApiClient(client_wrapper=self._client_wrapper)
        return self._federation_api

    @property
    def mission_api(self):
        if self._mission_api is None:
            from .mission_api.client import MissionApiClient

            self._mission_api = MissionApiClient(client_wrapper=self._client_wrapper)
        return self._mission_api

    @property
    def map_layers_api(self):
        if self._map_layers_api is None:
            from .map_layers_api.client import MapLayersApiClient

            self._map_layers_api = MapLayersApiClient(client_wrapper=self._client_wrapper)
        return self._map_layers_api

    @property
    def submission_api(self):
        if self._submission_api is None:
            from .submission_api.client import SubmissionApiClient

            self._submission_api = SubmissionApiClient(client_wrapper=self._client_wrapper)
        return self._submission_api

    @property
    def file_manager_api(self):
        if self._file_manager_api is None:
            from .file_manager_api.client import FileManagerApiClient

            self._file_manager_api = FileManagerApiClient(client_wrapper=self._client_wrapper)
        return self._file_manager_api

    @property
    def federation_config_api(self):
        if self._federation_config_api is None:
            from .federation_config_api.client import FederationConfigApiClient

            self._federation_config_api = FederationConfigApiClient(client_wrapper=self._client_wrapper)
        return self._federation_config_api

    @property
    def ex_check_api(self):
        if self._ex_check_api is None:
            from .ex_check_api.client import ExCheckApiClient

            self._ex_check_api = ExCheckApiClient(client_wrapper=self._client_wrapper)
        return self._ex_check_api

    @property
    def profile_admin_api(self):
        if self._profile_admin_api is None:
            from .profile_admin_api.client import ProfileAdminApiClient

            self._profile_admin_api = ProfileAdminApiClient(client_wrapper=self._client_wrapper)
        return self._profile_admin_api

    @property
    def data_feed_api(self):
        if self._data_feed_api is None:
            from .data_feed_api.client import DataFeedApiClient

            self._data_feed_api = DataFeedApiClient(client_wrapper=self._client_wrapper)
        return self._data_feed_api

    @property
    def ci_trap_report_api(self):
        if self._ci_trap_report_api is None:
            from .ci_trap_report_api.client import CiTrapReportApiClient

            self._ci_trap_report_api = CiTrapReportApiClient(client_wrapper=self._client_wrapper)
        return self._ci_trap_report_api

    @property
    def vbm_configuration_api(self):
        if self._vbm_configuration_api is None:
            from .vbm_configuration_api.client import VbmConfigurationApiClient

            self._vbm_configuration_api = VbmConfigurationApiClient(client_wrapper=self._client_wrapper)
        return self._vbm_configuration_api

    @property
    def registration_api(self):
        if self._registration_api is None:
            from .registration_api.client import RegistrationApiClient

            self._registration_api = RegistrationApiClient(client_wrapper=self._client_wrapper)
        return self._registration_api

    @property
    def locate_api(self):
        if self._locate_api is None:
            from .locate_api.client import LocateApiClient

            self._locate_api = LocateApiClient(client_wrapper=self._client_wrapper)
        return self._locate_api

    @property
    def file_configuration_api(self):
        if self._file_configuration_api is None:
            from .file_configuration_api.client import FileConfigurationApiClient

            self._file_configuration_api = FileConfigurationApiClient(client_wrapper=self._client_wrapper)
        return self._file_configuration_api

    @property
    def cert_manager_api(self):
        if self._cert_manager_api is None:
            from .cert_manager_api.client import CertManagerApiClient

            self._cert_manager_api = CertManagerApiClient(client_wrapper=self._client_wrapper)
        return self._cert_manager_api

    @property
    def repeater_api(self):
        if self._repeater_api is None:
            from .repeater_api.client import RepeaterApiClient

            self._repeater_api = RepeaterApiClient(client_wrapper=self._client_wrapper)
        return self._repeater_api

    @property
    def plugin_manager_api(self):
        if self._plugin_manager_api is None:
            from .plugin_manager_api.client import PluginManagerApiClient

            self._plugin_manager_api = PluginManagerApiClient(client_wrapper=self._client_wrapper)
        return self._plugin_manager_api

    @property
    def injection_api(self):
        if self._injection_api is None:
            from .injection_api.client import InjectionApiClient

            self._injection_api = InjectionApiClient(client_wrapper=self._client_wrapper)
        return self._injection_api

    @property
    def iconset_icon_api(self):
        if self._iconset_icon_api is None:
            from .iconset_icon_api.client import IconsetIconApiClient

            self._iconset_icon_api = IconsetIconApiClient(client_wrapper=self._client_wrapper)
        return self._iconset_icon_api

    @property
    def profile_api(self):
        if self._profile_api is None:
            from .profile_api.client import ProfileApiClient

            self._profile_api = ProfileApiClient(client_wrapper=self._client_wrapper)
        return self._profile_api

    @property
    def cot_query_api(self):
        if self._cot_query_api is None:
            from .cot_query_api.client import CotQueryApiClient

            self._cot_query_api = CotQueryApiClient(client_wrapper=self._client_wrapper)
        return self._cot_query_api

    @property
    def version_api(self):
        if self._version_api is None:
            from .version_api.client import VersionApiClient

            self._version_api = VersionApiClient(client_wrapper=self._client_wrapper)
        return self._version_api

    @property
    def home_api(self):
        if self._home_api is None:
            from .home_api.client import HomeApiClient

            self._home_api = HomeApiClient(client_wrapper=self._client_wrapper)
        return self._home_api

    @property
    def groups_api(self):
        if self._groups_api is None:
            from .groups_api.client import GroupsApiClient

            self._groups_api = GroupsApiClient(client_wrapper=self._client_wrapper)
        return self._groups_api

    @property
    def uid_search_api(self):
        if self._uid_search_api is None:
            from .uid_search_api.client import UidSearchApiClient

            self._uid_search_api = UidSearchApiClient(client_wrapper=self._client_wrapper)
        return self._uid_search_api

    @property
    def token_api(self):
        if self._token_api is None:
            from .token_api.client import TokenApiClient

            self._token_api = TokenApiClient(client_wrapper=self._client_wrapper)
        return self._token_api

    @property
    def sequence_api(self):
        if self._sequence_api is None:
            from .sequence_api.client import SequenceApiClient

            self._sequence_api = SequenceApiClient(client_wrapper=self._client_wrapper)
        return self._sequence_api

    @property
    def ldap_api(self):
        if self._ldap_api is None:
            from .ldap_api.client import LdapApiClient

            self._ldap_api = LdapApiClient(client_wrapper=self._client_wrapper)
        return self._ldap_api

    @property
    def cot_api(self):
        if self._cot_api is None:
            from .cot_api.client import CotApiClient

            self._cot_api = CotApiClient(client_wrapper=self._client_wrapper)
        return self._cot_api

    @property
    def cop_view_api(self):
        if self._cop_view_api is None:
            from .cop_view_api.client import CopViewApiClient

            self._cop_view_api = CopViewApiClient(client_wrapper=self._client_wrapper)
        return self._cop_view_api

    @property
    def contacts_api(self):
        if self._contacts_api is None:
            from .contacts_api.client import ContactsApiClient

            self._contacts_api = ContactsApiClient(client_wrapper=self._client_wrapper)
        return self._contacts_api

    @property
    def config_api(self):
        if self._config_api is None:
            from .config_api.client import ConfigApiClient

            self._config_api = ConfigApiClient(client_wrapper=self._client_wrapper)
        return self._config_api

    @property
    def contact_manager_api(self):
        if self._contact_manager_api is None:
            from .contact_manager_api.client import ContactManagerApiClient

            self._contact_manager_api = ContactManagerApiClient(client_wrapper=self._client_wrapper)
        return self._contact_manager_api

    @property
    def cert_manager_admin_api(self):
        if self._cert_manager_admin_api is None:
            from .cert_manager_admin_api.client import CertManagerAdminApiClient

            self._cert_manager_admin_api = CertManagerAdminApiClient(client_wrapper=self._client_wrapper)
        return self._cert_manager_admin_api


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
        self._o_auth_api: typing.Optional[AsyncOAuthApiClient] = None
        self._file_user_account_management_api: typing.Optional[AsyncFileUserAccountManagementApiClient] = None
        self._xmpp_api: typing.Optional[AsyncXmppApiClient] = None
        self._video_connection_manager_v2: typing.Optional[AsyncVideoConnectionManagerV2Client] = None
        self._metadata_api: typing.Optional[AsyncMetadataApiClient] = None
        self._subscription_api: typing.Optional[AsyncSubscriptionApiClient] = None
        self._security_authentication_api: typing.Optional[AsyncSecurityAuthenticationApiClient] = None
        self._retention_api: typing.Optional[AsyncRetentionApiClient] = None
        self._qo_s_api: typing.Optional[AsyncQoSApiClient] = None
        self._properties_api: typing.Optional[AsyncPropertiesApiClient] = None
        self._plugin_data_api: typing.Optional[AsyncPluginDataApiClient] = None
        self._federation_api: typing.Optional[AsyncFederationApiClient] = None
        self._mission_api: typing.Optional[AsyncMissionApiClient] = None
        self._map_layers_api: typing.Optional[AsyncMapLayersApiClient] = None
        self._submission_api: typing.Optional[AsyncSubmissionApiClient] = None
        self._file_manager_api: typing.Optional[AsyncFileManagerApiClient] = None
        self._federation_config_api: typing.Optional[AsyncFederationConfigApiClient] = None
        self._ex_check_api: typing.Optional[AsyncExCheckApiClient] = None
        self._profile_admin_api: typing.Optional[AsyncProfileAdminApiClient] = None
        self._data_feed_api: typing.Optional[AsyncDataFeedApiClient] = None
        self._ci_trap_report_api: typing.Optional[AsyncCiTrapReportApiClient] = None
        self._vbm_configuration_api: typing.Optional[AsyncVbmConfigurationApiClient] = None
        self._registration_api: typing.Optional[AsyncRegistrationApiClient] = None
        self._locate_api: typing.Optional[AsyncLocateApiClient] = None
        self._file_configuration_api: typing.Optional[AsyncFileConfigurationApiClient] = None
        self._cert_manager_api: typing.Optional[AsyncCertManagerApiClient] = None
        self._repeater_api: typing.Optional[AsyncRepeaterApiClient] = None
        self._plugin_manager_api: typing.Optional[AsyncPluginManagerApiClient] = None
        self._injection_api: typing.Optional[AsyncInjectionApiClient] = None
        self._iconset_icon_api: typing.Optional[AsyncIconsetIconApiClient] = None
        self._profile_api: typing.Optional[AsyncProfileApiClient] = None
        self._cot_query_api: typing.Optional[AsyncCotQueryApiClient] = None
        self._version_api: typing.Optional[AsyncVersionApiClient] = None
        self._home_api: typing.Optional[AsyncHomeApiClient] = None
        self._groups_api: typing.Optional[AsyncGroupsApiClient] = None
        self._uid_search_api: typing.Optional[AsyncUidSearchApiClient] = None
        self._token_api: typing.Optional[AsyncTokenApiClient] = None
        self._sequence_api: typing.Optional[AsyncSequenceApiClient] = None
        self._ldap_api: typing.Optional[AsyncLdapApiClient] = None
        self._cot_api: typing.Optional[AsyncCotApiClient] = None
        self._cop_view_api: typing.Optional[AsyncCopViewApiClient] = None
        self._contacts_api: typing.Optional[AsyncContactsApiClient] = None
        self._config_api: typing.Optional[AsyncConfigApiClient] = None
        self._contact_manager_api: typing.Optional[AsyncContactManagerApiClient] = None
        self._cert_manager_admin_api: typing.Optional[AsyncCertManagerAdminApiClient] = None

    @property
    def o_auth_api(self):
        if self._o_auth_api is None:
            from .o_auth_api.client import AsyncOAuthApiClient

            self._o_auth_api = AsyncOAuthApiClient(client_wrapper=self._client_wrapper)
        return self._o_auth_api

    @property
    def file_user_account_management_api(self):
        if self._file_user_account_management_api is None:
            from .file_user_account_management_api.client import AsyncFileUserAccountManagementApiClient

            self._file_user_account_management_api = AsyncFileUserAccountManagementApiClient(
                client_wrapper=self._client_wrapper
            )
        return self._file_user_account_management_api

    @property
    def xmpp_api(self):
        if self._xmpp_api is None:
            from .xmpp_api.client import AsyncXmppApiClient

            self._xmpp_api = AsyncXmppApiClient(client_wrapper=self._client_wrapper)
        return self._xmpp_api

    @property
    def video_connection_manager_v2(self):
        if self._video_connection_manager_v2 is None:
            from .video_connection_manager_v2.client import AsyncVideoConnectionManagerV2Client

            self._video_connection_manager_v2 = AsyncVideoConnectionManagerV2Client(client_wrapper=self._client_wrapper)
        return self._video_connection_manager_v2

    @property
    def metadata_api(self):
        if self._metadata_api is None:
            from .metadata_api.client import AsyncMetadataApiClient

            self._metadata_api = AsyncMetadataApiClient(client_wrapper=self._client_wrapper)
        return self._metadata_api

    @property
    def subscription_api(self):
        if self._subscription_api is None:
            from .subscription_api.client import AsyncSubscriptionApiClient

            self._subscription_api = AsyncSubscriptionApiClient(client_wrapper=self._client_wrapper)
        return self._subscription_api

    @property
    def security_authentication_api(self):
        if self._security_authentication_api is None:
            from .security_authentication_api.client import AsyncSecurityAuthenticationApiClient

            self._security_authentication_api = AsyncSecurityAuthenticationApiClient(
                client_wrapper=self._client_wrapper
            )
        return self._security_authentication_api

    @property
    def retention_api(self):
        if self._retention_api is None:
            from .retention_api.client import AsyncRetentionApiClient

            self._retention_api = AsyncRetentionApiClient(client_wrapper=self._client_wrapper)
        return self._retention_api

    @property
    def qo_s_api(self):
        if self._qo_s_api is None:
            from .qo_s_api.client import AsyncQoSApiClient

            self._qo_s_api = AsyncQoSApiClient(client_wrapper=self._client_wrapper)
        return self._qo_s_api

    @property
    def properties_api(self):
        if self._properties_api is None:
            from .properties_api.client import AsyncPropertiesApiClient

            self._properties_api = AsyncPropertiesApiClient(client_wrapper=self._client_wrapper)
        return self._properties_api

    @property
    def plugin_data_api(self):
        if self._plugin_data_api is None:
            from .plugin_data_api.client import AsyncPluginDataApiClient

            self._plugin_data_api = AsyncPluginDataApiClient(client_wrapper=self._client_wrapper)
        return self._plugin_data_api

    @property
    def federation_api(self):
        if self._federation_api is None:
            from .federation_api.client import AsyncFederationApiClient

            self._federation_api = AsyncFederationApiClient(client_wrapper=self._client_wrapper)
        return self._federation_api

    @property
    def mission_api(self):
        if self._mission_api is None:
            from .mission_api.client import AsyncMissionApiClient

            self._mission_api = AsyncMissionApiClient(client_wrapper=self._client_wrapper)
        return self._mission_api

    @property
    def map_layers_api(self):
        if self._map_layers_api is None:
            from .map_layers_api.client import AsyncMapLayersApiClient

            self._map_layers_api = AsyncMapLayersApiClient(client_wrapper=self._client_wrapper)
        return self._map_layers_api

    @property
    def submission_api(self):
        if self._submission_api is None:
            from .submission_api.client import AsyncSubmissionApiClient

            self._submission_api = AsyncSubmissionApiClient(client_wrapper=self._client_wrapper)
        return self._submission_api

    @property
    def file_manager_api(self):
        if self._file_manager_api is None:
            from .file_manager_api.client import AsyncFileManagerApiClient

            self._file_manager_api = AsyncFileManagerApiClient(client_wrapper=self._client_wrapper)
        return self._file_manager_api

    @property
    def federation_config_api(self):
        if self._federation_config_api is None:
            from .federation_config_api.client import AsyncFederationConfigApiClient

            self._federation_config_api = AsyncFederationConfigApiClient(client_wrapper=self._client_wrapper)
        return self._federation_config_api

    @property
    def ex_check_api(self):
        if self._ex_check_api is None:
            from .ex_check_api.client import AsyncExCheckApiClient

            self._ex_check_api = AsyncExCheckApiClient(client_wrapper=self._client_wrapper)
        return self._ex_check_api

    @property
    def profile_admin_api(self):
        if self._profile_admin_api is None:
            from .profile_admin_api.client import AsyncProfileAdminApiClient

            self._profile_admin_api = AsyncProfileAdminApiClient(client_wrapper=self._client_wrapper)
        return self._profile_admin_api

    @property
    def data_feed_api(self):
        if self._data_feed_api is None:
            from .data_feed_api.client import AsyncDataFeedApiClient

            self._data_feed_api = AsyncDataFeedApiClient(client_wrapper=self._client_wrapper)
        return self._data_feed_api

    @property
    def ci_trap_report_api(self):
        if self._ci_trap_report_api is None:
            from .ci_trap_report_api.client import AsyncCiTrapReportApiClient

            self._ci_trap_report_api = AsyncCiTrapReportApiClient(client_wrapper=self._client_wrapper)
        return self._ci_trap_report_api

    @property
    def vbm_configuration_api(self):
        if self._vbm_configuration_api is None:
            from .vbm_configuration_api.client import AsyncVbmConfigurationApiClient

            self._vbm_configuration_api = AsyncVbmConfigurationApiClient(client_wrapper=self._client_wrapper)
        return self._vbm_configuration_api

    @property
    def registration_api(self):
        if self._registration_api is None:
            from .registration_api.client import AsyncRegistrationApiClient

            self._registration_api = AsyncRegistrationApiClient(client_wrapper=self._client_wrapper)
        return self._registration_api

    @property
    def locate_api(self):
        if self._locate_api is None:
            from .locate_api.client import AsyncLocateApiClient

            self._locate_api = AsyncLocateApiClient(client_wrapper=self._client_wrapper)
        return self._locate_api

    @property
    def file_configuration_api(self):
        if self._file_configuration_api is None:
            from .file_configuration_api.client import AsyncFileConfigurationApiClient

            self._file_configuration_api = AsyncFileConfigurationApiClient(client_wrapper=self._client_wrapper)
        return self._file_configuration_api

    @property
    def cert_manager_api(self):
        if self._cert_manager_api is None:
            from .cert_manager_api.client import AsyncCertManagerApiClient

            self._cert_manager_api = AsyncCertManagerApiClient(client_wrapper=self._client_wrapper)
        return self._cert_manager_api

    @property
    def repeater_api(self):
        if self._repeater_api is None:
            from .repeater_api.client import AsyncRepeaterApiClient

            self._repeater_api = AsyncRepeaterApiClient(client_wrapper=self._client_wrapper)
        return self._repeater_api

    @property
    def plugin_manager_api(self):
        if self._plugin_manager_api is None:
            from .plugin_manager_api.client import AsyncPluginManagerApiClient

            self._plugin_manager_api = AsyncPluginManagerApiClient(client_wrapper=self._client_wrapper)
        return self._plugin_manager_api

    @property
    def injection_api(self):
        if self._injection_api is None:
            from .injection_api.client import AsyncInjectionApiClient

            self._injection_api = AsyncInjectionApiClient(client_wrapper=self._client_wrapper)
        return self._injection_api

    @property
    def iconset_icon_api(self):
        if self._iconset_icon_api is None:
            from .iconset_icon_api.client import AsyncIconsetIconApiClient

            self._iconset_icon_api = AsyncIconsetIconApiClient(client_wrapper=self._client_wrapper)
        return self._iconset_icon_api

    @property
    def profile_api(self):
        if self._profile_api is None:
            from .profile_api.client import AsyncProfileApiClient

            self._profile_api = AsyncProfileApiClient(client_wrapper=self._client_wrapper)
        return self._profile_api

    @property
    def cot_query_api(self):
        if self._cot_query_api is None:
            from .cot_query_api.client import AsyncCotQueryApiClient

            self._cot_query_api = AsyncCotQueryApiClient(client_wrapper=self._client_wrapper)
        return self._cot_query_api

    @property
    def version_api(self):
        if self._version_api is None:
            from .version_api.client import AsyncVersionApiClient

            self._version_api = AsyncVersionApiClient(client_wrapper=self._client_wrapper)
        return self._version_api

    @property
    def home_api(self):
        if self._home_api is None:
            from .home_api.client import AsyncHomeApiClient

            self._home_api = AsyncHomeApiClient(client_wrapper=self._client_wrapper)
        return self._home_api

    @property
    def groups_api(self):
        if self._groups_api is None:
            from .groups_api.client import AsyncGroupsApiClient

            self._groups_api = AsyncGroupsApiClient(client_wrapper=self._client_wrapper)
        return self._groups_api

    @property
    def uid_search_api(self):
        if self._uid_search_api is None:
            from .uid_search_api.client import AsyncUidSearchApiClient

            self._uid_search_api = AsyncUidSearchApiClient(client_wrapper=self._client_wrapper)
        return self._uid_search_api

    @property
    def token_api(self):
        if self._token_api is None:
            from .token_api.client import AsyncTokenApiClient

            self._token_api = AsyncTokenApiClient(client_wrapper=self._client_wrapper)
        return self._token_api

    @property
    def sequence_api(self):
        if self._sequence_api is None:
            from .sequence_api.client import AsyncSequenceApiClient

            self._sequence_api = AsyncSequenceApiClient(client_wrapper=self._client_wrapper)
        return self._sequence_api

    @property
    def ldap_api(self):
        if self._ldap_api is None:
            from .ldap_api.client import AsyncLdapApiClient

            self._ldap_api = AsyncLdapApiClient(client_wrapper=self._client_wrapper)
        return self._ldap_api

    @property
    def cot_api(self):
        if self._cot_api is None:
            from .cot_api.client import AsyncCotApiClient

            self._cot_api = AsyncCotApiClient(client_wrapper=self._client_wrapper)
        return self._cot_api

    @property
    def cop_view_api(self):
        if self._cop_view_api is None:
            from .cop_view_api.client import AsyncCopViewApiClient

            self._cop_view_api = AsyncCopViewApiClient(client_wrapper=self._client_wrapper)
        return self._cop_view_api

    @property
    def contacts_api(self):
        if self._contacts_api is None:
            from .contacts_api.client import AsyncContactsApiClient

            self._contacts_api = AsyncContactsApiClient(client_wrapper=self._client_wrapper)
        return self._contacts_api

    @property
    def config_api(self):
        if self._config_api is None:
            from .config_api.client import AsyncConfigApiClient

            self._config_api = AsyncConfigApiClient(client_wrapper=self._client_wrapper)
        return self._config_api

    @property
    def contact_manager_api(self):
        if self._contact_manager_api is None:
            from .contact_manager_api.client import AsyncContactManagerApiClient

            self._contact_manager_api = AsyncContactManagerApiClient(client_wrapper=self._client_wrapper)
        return self._contact_manager_api

    @property
    def cert_manager_admin_api(self):
        if self._cert_manager_admin_api is None:
            from .cert_manager_admin_api.client import AsyncCertManagerAdminApiClient

            self._cert_manager_admin_api = AsyncCertManagerAdminApiClient(client_wrapper=self._client_wrapper)
        return self._cert_manager_admin_api


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
