



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .announce import Announce
    from .api_response_authentication_config_info import ApiResponseAuthenticationConfigInfo
    from .api_response_boolean import ApiResponseBoolean
    from .api_response_collection_group import ApiResponseCollectionGroup
    from .api_response_collection_injector_config import ApiResponseCollectionInjectorConfig
    from .api_response_collection_map_layer import ApiResponseCollectionMapLayer
    from .api_response_collection_map_string_string import ApiResponseCollectionMapStringString
    from .api_response_collection_plugin_info import ApiResponseCollectionPluginInfo
    from .api_response_collection_string import ApiResponseCollectionString
    from .api_response_connection_modify_result import ApiResponseConnectionModifyResult
    from .api_response_connection_status import ApiResponseConnectionStatus
    from .api_response_data_feed import ApiResponseDataFeed
    from .api_response_data_feed_stats import ApiResponseDataFeedStats
    from .api_response_entry_integer_integer import ApiResponseEntryIntegerInteger
    from .api_response_entry_integer_integer_data import ApiResponseEntryIntegerIntegerData
    from .api_response_entry_string_string import ApiResponseEntryStringString
    from .api_response_entry_string_string_data import ApiResponseEntryStringStringData
    from .api_response_external_mission_data import ApiResponseExternalMissionData
    from .api_response_federate import ApiResponseFederate
    from .api_response_federate_mission_per_connection_settings import ApiResponseFederateMissionPerConnectionSettings
    from .api_response_federation_config_info import ApiResponseFederationConfigInfo
    from .api_response_federation_outgoing import ApiResponseFederationOutgoing
    from .api_response_group import ApiResponseGroup
    from .api_response_input import ApiResponseInput
    from .api_response_input_metric import ApiResponseInputMetric
    from .api_response_integer import ApiResponseInteger
    from .api_response_list_certificate_summary import ApiResponseListCertificateSummary
    from .api_response_list_client_endpoint import ApiResponseListClientEndpoint
    from .api_response_list_connection_info_summary import ApiResponseListConnectionInfoSummary
    from .api_response_list_cot_search import ApiResponseListCotSearch
    from .api_response_list_data_feed import ApiResponseListDataFeed
    from .api_response_list_data_feed_stats import ApiResponseListDataFeedStats
    from .api_response_list_entry_entry_string_string_string import ApiResponseListEntryEntryStringStringString
    from .api_response_list_entry_entry_string_string_string_data_item import (
        ApiResponseListEntryEntryStringStringStringDataItem,
    )
    from .api_response_list_entry_entry_string_string_string_data_item_key import (
        ApiResponseListEntryEntryStringStringStringDataItemKey,
    )
    from .api_response_list_entry_string_string import ApiResponseListEntryStringString
    from .api_response_list_entry_string_string_data_item import ApiResponseListEntryStringStringDataItem
    from .api_response_list_federate_ca_group_association import ApiResponseListFederateCaGroupAssociation
    from .api_response_list_federate_group_association import ApiResponseListFederateGroupAssociation
    from .api_response_list_log_entry import ApiResponseListLogEntry
    from .api_response_list_mission import ApiResponseListMission
    from .api_response_list_mission_change import ApiResponseListMissionChange
    from .api_response_list_mission_invitation import ApiResponseListMissionInvitation
    from .api_response_list_mission_layer import ApiResponseListMissionLayer
    from .api_response_list_mission_subscription import ApiResponseListMissionSubscription
    from .api_response_list_outbound_group_hop_limit import ApiResponseListOutboundGroupHopLimit
    from .api_response_list_profile import ApiResponseListProfile
    from .api_response_list_profile_directory import ApiResponseListProfileDirectory
    from .api_response_list_profile_file import ApiResponseListProfileFile
    from .api_response_list_repeatable import ApiResponseListRepeatable
    from .api_response_list_resource import ApiResponseListResource
    from .api_response_list_string import ApiResponseListString
    from .api_response_list_tak_cert import ApiResponseListTakCert
    from .api_response_list_token_result import ApiResponseListTokenResult
    from .api_response_list_uid_result import ApiResponseListUidResult
    from .api_response_log_entry import ApiResponseLogEntry
    from .api_response_map_layer import ApiResponseMapLayer
    from .api_response_map_string_collection_string import ApiResponseMapStringCollectionString
    from .api_response_map_string_integer import ApiResponseMapStringInteger
    from .api_response_map_string_string import ApiResponseMapStringString
    from .api_response_messaging_config_info import ApiResponseMessagingConfigInfo
    from .api_response_mission import ApiResponseMission
    from .api_response_mission_archive_config import ApiResponseMissionArchiveConfig
    from .api_response_mission_layer import ApiResponseMissionLayer
    from .api_response_mission_role import ApiResponseMissionRole
    from .api_response_mission_subscription import ApiResponseMissionSubscription
    from .api_response_navigable_set_resource import ApiResponseNavigableSetResource
    from .api_response_predicate_data_feed import ApiResponsePredicateDataFeed
    from .api_response_profile import ApiResponseProfile
    from .api_response_profile_file import ApiResponseProfileFile
    from .api_response_qos import ApiResponseQos
    from .api_response_security_config_info import ApiResponseSecurityConfigInfo
    from .api_response_server_config import ApiResponseServerConfig
    from .api_response_set_cop_hierarchy_node import ApiResponseSetCopHierarchyNode
    from .api_response_set_injector_config import ApiResponseSetInjectorConfig
    from .api_response_set_mission import ApiResponseSetMission
    from .api_response_set_mission_change import ApiResponseSetMissionChange
    from .api_response_set_mission_invitation import ApiResponseSetMissionInvitation
    from .api_response_set_string import ApiResponseSetString
    from .api_response_set_subscription_info import ApiResponseSetSubscriptionInfo
    from .api_response_sorted_set_federate import ApiResponseSortedSetFederate
    from .api_response_sorted_set_input_metric import ApiResponseSortedSetInputMetric
    from .api_response_sorted_set_ldap_group import ApiResponseSortedSetLdapGroup
    from .api_response_sorted_set_outgoing_connection_summary import ApiResponseSortedSetOutgoingConnectionSummary
    from .api_response_sorted_set_remote_contact import ApiResponseSortedSetRemoteContact
    from .api_response_sorted_set_user import ApiResponseSortedSetUser
    from .api_response_string import ApiResponseString
    from .api_response_subscription_info import ApiResponseSubscriptionInfo
    from .api_response_tak_cert import ApiResponseTakCert
    from .api_response_user_groups import ApiResponseUserGroups
    from .async_ import Async
    from .auth import Auth
    from .auth_server import AuthServer
    from .authentication_config_info import AuthenticationConfigInfo
    from .bounding_box import BoundingBox
    from .buffer import Buffer
    from .certificate_config import CertificateConfig
    from .certificate_signing import CertificateSigning
    from .certificate_signing_ca import CertificateSigningCa
    from .certificate_summary import CertificateSummary
    from .citrap import Citrap
    from .client import Client
    from .client_endpoint import ClientEndpoint
    from .cluster import Cluster
    from .configuration import Configuration
    from .connection import Connection
    from .connection_info import ConnectionInfo
    from .connection_info_ca_cert import ConnectionInfoCaCert
    from .connection_info_ca_cert_issuer_dn import ConnectionInfoCaCertIssuerDn
    from .connection_info_ca_cert_issuer_x500principal import ConnectionInfoCaCertIssuerX500Principal
    from .connection_info_ca_cert_public_key import ConnectionInfoCaCertPublicKey
    from .connection_info_ca_cert_subject_dn import ConnectionInfoCaCertSubjectDn
    from .connection_info_ca_cert_subject_x500principal import ConnectionInfoCaCertSubjectX500Principal
    from .connection_info_cert import ConnectionInfoCert
    from .connection_info_cert_issuer_dn import ConnectionInfoCertIssuerDn
    from .connection_info_cert_issuer_x500principal import ConnectionInfoCertIssuerX500Principal
    from .connection_info_cert_public_key import ConnectionInfoCertPublicKey
    from .connection_info_cert_subject_dn import ConnectionInfoCertSubjectDn
    from .connection_info_cert_subject_x500principal import ConnectionInfoCertSubjectX500Principal
    from .connection_info_processed_count import ConnectionInfoProcessedCount
    from .connection_info_read_count import ConnectionInfoReadCount
    from .connection_info_summary import ConnectionInfoSummary
    from .connection_info_summary_connection_status_value import ConnectionInfoSummaryConnectionStatusValue
    from .connection_modify_result import ConnectionModifyResult
    from .connection_status import ConnectionStatus
    from .connection_status_connection_status_value import ConnectionStatusConnectionStatusValue
    from .connector import Connector
    from .contact_api import ContactApi
    from .coordinate import Coordinate
    from .coordinate_sequence import CoordinateSequence
    from .coordinate_sequence_factory import CoordinateSequenceFactory
    from .cop_hierarchy_node import CopHierarchyNode
    from .cot_search import CotSearch
    from .cot_search_status import CotSearchStatus
    from .crl import Crl
    from .data_feed import DataFeed
    from .data_feed_auth import DataFeedAuth
    from .data_feed_stats import DataFeedStats
    from .delivery_rate_limiter import DeliveryRateLimiter
    from .dissemination import Dissemination
    from .docs import Docs
    from .dos_limit_rule import DosLimitRule
    from .dos_rate_limiter import DosRateLimiter
    from .dropfilter import Dropfilter
    from .email import Email
    from .endpoint import Endpoint
    from .envelope import Envelope
    from .external_mission_data import ExternalMissionData
    from .federate import Federate
    from .federate_ca import FederateCa
    from .federate_ca_group_association import FederateCaGroupAssociation
    from .federate_ca_group_association_direction import FederateCaGroupAssociationDirection
    from .federate_group_association import FederateGroupAssociation
    from .federate_group_association_direction import FederateGroupAssociationDirection
    from .federate_mission_per_connection_settings import FederateMissionPerConnectionSettings
    from .federation import Federation
    from .federation_config_info import FederationConfigInfo
    from .federation_outgoing import FederationOutgoing
    from .federation_port import FederationPort
    from .federation_server import FederationServer
    from .feed_v2 import FeedV2
    from .ferry import Ferry
    from .file import File
    from .file_configuration_model import FileConfigurationModel
    from .file_filter import FileFilter
    from .filter import Filter
    from .flowtag import Flowtag
    from .geocache import Geocache
    from .geometry import Geometry
    from .geometry_factory import GeometryFactory
    from .geospatial_filter import GeospatialFilter
    from .group import Group
    from .group_direction import GroupDirection
    from .group_mapping import GroupMapping
    from .group_name_model import GroupNameModel
    from .group_type import GroupType
    from .header import Header
    from .injectionfilter import Injectionfilter
    from .injector_config import InjectorConfig
    from .input import Input
    from .input_auth import InputAuth
    from .input_metric import InputMetric
    from .latest_sa import LatestSa
    from .ldap import Ldap
    from .ldap_group import LdapGroup
    from .ldap_ldap_security_type import LdapLdapSecurityType
    from .ldap_style import LdapStyle
    from .locate import Locate
    from .location import Location
    from .log_entry import LogEntry
    from .logging import Logging
    from .map_layer import MapLayer
    from .messaging_config_info import MessagingConfigInfo
    from .microsoft_ca_config import MicrosoftCaConfig
    from .mission import Mission
    from .mission_add_map_layer import MissionAddMapLayer
    from .mission_add_resource import MissionAddResource
    from .mission_add_string import MissionAddString
    from .mission_archive_config import MissionArchiveConfig
    from .mission_change import MissionChange
    from .mission_change_type import MissionChangeType
    from .mission_content import MissionContent
    from .mission_disruption_tolerance import MissionDisruptionTolerance
    from .mission_feed import MissionFeed
    from .mission_invitation import MissionInvitation
    from .mission_layer import MissionLayer
    from .mission_layer_type import MissionLayerType
    from .mission_role import MissionRole
    from .mission_role_type import MissionRoleType
    from .mission_subscription import MissionSubscription
    from .mission_tls import MissionTls
    from .name_entries import NameEntries
    from .name_entry import NameEntry
    from .network import Network
    from .oauth import Oauth
    from .outbound_group_hop_limit import OutboundGroupHopLimit
    from .outgoing_connection_summary import OutgoingConnectionSummary
    from .plugin_info import PluginInfo
    from .plugins import Plugins
    from .point import Point
    from .precision_model import PrecisionModel
    from .predicate_data_feed import PredicateDataFeed
    from .priority import Priority
    from .profile import Profile
    from .profile_directory import ProfileDirectory
    from .profile_file import ProfileFile
    from .qos import Qos
    from .queue import Queue
    from .rate_limit_rule import RateLimitRule
    from .read_rate_limiter import ReadRateLimiter
    from .remote_contact import RemoteContact
    from .remote_subscription import RemoteSubscription
    from .remote_subscription_metrics import RemoteSubscriptionMetrics
    from .repeatable import Repeatable
    from .repeatable_type import RepeatableType
    from .repeater import Repeater
    from .repository import Repository
    from .resource import Resource
    from .scrubber import Scrubber
    from .security import Security
    from .security_config_info import SecurityConfigInfo
    from .server_config import ServerConfig
    from .simple_group_with_users_model import SimpleGroupWithUsersModel
    from .simple_user_group_model import SimpleUserGroupModel
    from .static import Static
    from .streamingbroker import Streamingbroker
    from .submission import Submission
    from .subscription import Subscription
    from .subscription_info import SubscriptionInfo
    from .tak_cert import TakCert
    from .tak_server_ca_config import TakServerCaConfig
    from .tak_user import TakUser
    from .thumbnail import Thumbnail
    from .tls import Tls
    from .token_result import TokenResult
    from .type import Type
    from .typefilter import Typefilter
    from .uid_details import UidDetails
    from .uid_inject import UidInject
    from .uid_result import UidResult
    from .urladd import Urladd
    from .user import User
    from .user_connection_type import UserConnectionType
    from .user_groups import UserGroups
    from .user_password_model import UserPasswordModel
    from .username_model import UsernameModel
    from .v1tls import V1Tls
    from .vbm import Vbm
    from .vbm_configuration_model import VbmConfigurationModel
    from .version_info import VersionInfo
    from .video_collections import VideoCollections
    from .video_connection import VideoConnection
    from .whitelist import Whitelist
    from .xmpp import Xmpp
_dynamic_imports: typing.Dict[str, str] = {
    "Announce": ".announce",
    "ApiResponseAuthenticationConfigInfo": ".api_response_authentication_config_info",
    "ApiResponseBoolean": ".api_response_boolean",
    "ApiResponseCollectionGroup": ".api_response_collection_group",
    "ApiResponseCollectionInjectorConfig": ".api_response_collection_injector_config",
    "ApiResponseCollectionMapLayer": ".api_response_collection_map_layer",
    "ApiResponseCollectionMapStringString": ".api_response_collection_map_string_string",
    "ApiResponseCollectionPluginInfo": ".api_response_collection_plugin_info",
    "ApiResponseCollectionString": ".api_response_collection_string",
    "ApiResponseConnectionModifyResult": ".api_response_connection_modify_result",
    "ApiResponseConnectionStatus": ".api_response_connection_status",
    "ApiResponseDataFeed": ".api_response_data_feed",
    "ApiResponseDataFeedStats": ".api_response_data_feed_stats",
    "ApiResponseEntryIntegerInteger": ".api_response_entry_integer_integer",
    "ApiResponseEntryIntegerIntegerData": ".api_response_entry_integer_integer_data",
    "ApiResponseEntryStringString": ".api_response_entry_string_string",
    "ApiResponseEntryStringStringData": ".api_response_entry_string_string_data",
    "ApiResponseExternalMissionData": ".api_response_external_mission_data",
    "ApiResponseFederate": ".api_response_federate",
    "ApiResponseFederateMissionPerConnectionSettings": ".api_response_federate_mission_per_connection_settings",
    "ApiResponseFederationConfigInfo": ".api_response_federation_config_info",
    "ApiResponseFederationOutgoing": ".api_response_federation_outgoing",
    "ApiResponseGroup": ".api_response_group",
    "ApiResponseInput": ".api_response_input",
    "ApiResponseInputMetric": ".api_response_input_metric",
    "ApiResponseInteger": ".api_response_integer",
    "ApiResponseListCertificateSummary": ".api_response_list_certificate_summary",
    "ApiResponseListClientEndpoint": ".api_response_list_client_endpoint",
    "ApiResponseListConnectionInfoSummary": ".api_response_list_connection_info_summary",
    "ApiResponseListCotSearch": ".api_response_list_cot_search",
    "ApiResponseListDataFeed": ".api_response_list_data_feed",
    "ApiResponseListDataFeedStats": ".api_response_list_data_feed_stats",
    "ApiResponseListEntryEntryStringStringString": ".api_response_list_entry_entry_string_string_string",
    "ApiResponseListEntryEntryStringStringStringDataItem": ".api_response_list_entry_entry_string_string_string_data_item",
    "ApiResponseListEntryEntryStringStringStringDataItemKey": ".api_response_list_entry_entry_string_string_string_data_item_key",
    "ApiResponseListEntryStringString": ".api_response_list_entry_string_string",
    "ApiResponseListEntryStringStringDataItem": ".api_response_list_entry_string_string_data_item",
    "ApiResponseListFederateCaGroupAssociation": ".api_response_list_federate_ca_group_association",
    "ApiResponseListFederateGroupAssociation": ".api_response_list_federate_group_association",
    "ApiResponseListLogEntry": ".api_response_list_log_entry",
    "ApiResponseListMission": ".api_response_list_mission",
    "ApiResponseListMissionChange": ".api_response_list_mission_change",
    "ApiResponseListMissionInvitation": ".api_response_list_mission_invitation",
    "ApiResponseListMissionLayer": ".api_response_list_mission_layer",
    "ApiResponseListMissionSubscription": ".api_response_list_mission_subscription",
    "ApiResponseListOutboundGroupHopLimit": ".api_response_list_outbound_group_hop_limit",
    "ApiResponseListProfile": ".api_response_list_profile",
    "ApiResponseListProfileDirectory": ".api_response_list_profile_directory",
    "ApiResponseListProfileFile": ".api_response_list_profile_file",
    "ApiResponseListRepeatable": ".api_response_list_repeatable",
    "ApiResponseListResource": ".api_response_list_resource",
    "ApiResponseListString": ".api_response_list_string",
    "ApiResponseListTakCert": ".api_response_list_tak_cert",
    "ApiResponseListTokenResult": ".api_response_list_token_result",
    "ApiResponseListUidResult": ".api_response_list_uid_result",
    "ApiResponseLogEntry": ".api_response_log_entry",
    "ApiResponseMapLayer": ".api_response_map_layer",
    "ApiResponseMapStringCollectionString": ".api_response_map_string_collection_string",
    "ApiResponseMapStringInteger": ".api_response_map_string_integer",
    "ApiResponseMapStringString": ".api_response_map_string_string",
    "ApiResponseMessagingConfigInfo": ".api_response_messaging_config_info",
    "ApiResponseMission": ".api_response_mission",
    "ApiResponseMissionArchiveConfig": ".api_response_mission_archive_config",
    "ApiResponseMissionLayer": ".api_response_mission_layer",
    "ApiResponseMissionRole": ".api_response_mission_role",
    "ApiResponseMissionSubscription": ".api_response_mission_subscription",
    "ApiResponseNavigableSetResource": ".api_response_navigable_set_resource",
    "ApiResponsePredicateDataFeed": ".api_response_predicate_data_feed",
    "ApiResponseProfile": ".api_response_profile",
    "ApiResponseProfileFile": ".api_response_profile_file",
    "ApiResponseQos": ".api_response_qos",
    "ApiResponseSecurityConfigInfo": ".api_response_security_config_info",
    "ApiResponseServerConfig": ".api_response_server_config",
    "ApiResponseSetCopHierarchyNode": ".api_response_set_cop_hierarchy_node",
    "ApiResponseSetInjectorConfig": ".api_response_set_injector_config",
    "ApiResponseSetMission": ".api_response_set_mission",
    "ApiResponseSetMissionChange": ".api_response_set_mission_change",
    "ApiResponseSetMissionInvitation": ".api_response_set_mission_invitation",
    "ApiResponseSetString": ".api_response_set_string",
    "ApiResponseSetSubscriptionInfo": ".api_response_set_subscription_info",
    "ApiResponseSortedSetFederate": ".api_response_sorted_set_federate",
    "ApiResponseSortedSetInputMetric": ".api_response_sorted_set_input_metric",
    "ApiResponseSortedSetLdapGroup": ".api_response_sorted_set_ldap_group",
    "ApiResponseSortedSetOutgoingConnectionSummary": ".api_response_sorted_set_outgoing_connection_summary",
    "ApiResponseSortedSetRemoteContact": ".api_response_sorted_set_remote_contact",
    "ApiResponseSortedSetUser": ".api_response_sorted_set_user",
    "ApiResponseString": ".api_response_string",
    "ApiResponseSubscriptionInfo": ".api_response_subscription_info",
    "ApiResponseTakCert": ".api_response_tak_cert",
    "ApiResponseUserGroups": ".api_response_user_groups",
    "Async": ".async_",
    "Auth": ".auth",
    "AuthServer": ".auth_server",
    "AuthenticationConfigInfo": ".authentication_config_info",
    "BoundingBox": ".bounding_box",
    "Buffer": ".buffer",
    "CertificateConfig": ".certificate_config",
    "CertificateSigning": ".certificate_signing",
    "CertificateSigningCa": ".certificate_signing_ca",
    "CertificateSummary": ".certificate_summary",
    "Citrap": ".citrap",
    "Client": ".client",
    "ClientEndpoint": ".client_endpoint",
    "Cluster": ".cluster",
    "Configuration": ".configuration",
    "Connection": ".connection",
    "ConnectionInfo": ".connection_info",
    "ConnectionInfoCaCert": ".connection_info_ca_cert",
    "ConnectionInfoCaCertIssuerDn": ".connection_info_ca_cert_issuer_dn",
    "ConnectionInfoCaCertIssuerX500Principal": ".connection_info_ca_cert_issuer_x500principal",
    "ConnectionInfoCaCertPublicKey": ".connection_info_ca_cert_public_key",
    "ConnectionInfoCaCertSubjectDn": ".connection_info_ca_cert_subject_dn",
    "ConnectionInfoCaCertSubjectX500Principal": ".connection_info_ca_cert_subject_x500principal",
    "ConnectionInfoCert": ".connection_info_cert",
    "ConnectionInfoCertIssuerDn": ".connection_info_cert_issuer_dn",
    "ConnectionInfoCertIssuerX500Principal": ".connection_info_cert_issuer_x500principal",
    "ConnectionInfoCertPublicKey": ".connection_info_cert_public_key",
    "ConnectionInfoCertSubjectDn": ".connection_info_cert_subject_dn",
    "ConnectionInfoCertSubjectX500Principal": ".connection_info_cert_subject_x500principal",
    "ConnectionInfoProcessedCount": ".connection_info_processed_count",
    "ConnectionInfoReadCount": ".connection_info_read_count",
    "ConnectionInfoSummary": ".connection_info_summary",
    "ConnectionInfoSummaryConnectionStatusValue": ".connection_info_summary_connection_status_value",
    "ConnectionModifyResult": ".connection_modify_result",
    "ConnectionStatus": ".connection_status",
    "ConnectionStatusConnectionStatusValue": ".connection_status_connection_status_value",
    "Connector": ".connector",
    "ContactApi": ".contact_api",
    "Coordinate": ".coordinate",
    "CoordinateSequence": ".coordinate_sequence",
    "CoordinateSequenceFactory": ".coordinate_sequence_factory",
    "CopHierarchyNode": ".cop_hierarchy_node",
    "CotSearch": ".cot_search",
    "CotSearchStatus": ".cot_search_status",
    "Crl": ".crl",
    "DataFeed": ".data_feed",
    "DataFeedAuth": ".data_feed_auth",
    "DataFeedStats": ".data_feed_stats",
    "DeliveryRateLimiter": ".delivery_rate_limiter",
    "Dissemination": ".dissemination",
    "Docs": ".docs",
    "DosLimitRule": ".dos_limit_rule",
    "DosRateLimiter": ".dos_rate_limiter",
    "Dropfilter": ".dropfilter",
    "Email": ".email",
    "Endpoint": ".endpoint",
    "Envelope": ".envelope",
    "ExternalMissionData": ".external_mission_data",
    "Federate": ".federate",
    "FederateCa": ".federate_ca",
    "FederateCaGroupAssociation": ".federate_ca_group_association",
    "FederateCaGroupAssociationDirection": ".federate_ca_group_association_direction",
    "FederateGroupAssociation": ".federate_group_association",
    "FederateGroupAssociationDirection": ".federate_group_association_direction",
    "FederateMissionPerConnectionSettings": ".federate_mission_per_connection_settings",
    "Federation": ".federation",
    "FederationConfigInfo": ".federation_config_info",
    "FederationOutgoing": ".federation_outgoing",
    "FederationPort": ".federation_port",
    "FederationServer": ".federation_server",
    "FeedV2": ".feed_v2",
    "Ferry": ".ferry",
    "File": ".file",
    "FileConfigurationModel": ".file_configuration_model",
    "FileFilter": ".file_filter",
    "Filter": ".filter",
    "Flowtag": ".flowtag",
    "Geocache": ".geocache",
    "Geometry": ".geometry",
    "GeometryFactory": ".geometry_factory",
    "GeospatialFilter": ".geospatial_filter",
    "Group": ".group",
    "GroupDirection": ".group_direction",
    "GroupMapping": ".group_mapping",
    "GroupNameModel": ".group_name_model",
    "GroupType": ".group_type",
    "Header": ".header",
    "Injectionfilter": ".injectionfilter",
    "InjectorConfig": ".injector_config",
    "Input": ".input",
    "InputAuth": ".input_auth",
    "InputMetric": ".input_metric",
    "LatestSa": ".latest_sa",
    "Ldap": ".ldap",
    "LdapGroup": ".ldap_group",
    "LdapLdapSecurityType": ".ldap_ldap_security_type",
    "LdapStyle": ".ldap_style",
    "Locate": ".locate",
    "Location": ".location",
    "LogEntry": ".log_entry",
    "Logging": ".logging",
    "MapLayer": ".map_layer",
    "MessagingConfigInfo": ".messaging_config_info",
    "MicrosoftCaConfig": ".microsoft_ca_config",
    "Mission": ".mission",
    "MissionAddMapLayer": ".mission_add_map_layer",
    "MissionAddResource": ".mission_add_resource",
    "MissionAddString": ".mission_add_string",
    "MissionArchiveConfig": ".mission_archive_config",
    "MissionChange": ".mission_change",
    "MissionChangeType": ".mission_change_type",
    "MissionContent": ".mission_content",
    "MissionDisruptionTolerance": ".mission_disruption_tolerance",
    "MissionFeed": ".mission_feed",
    "MissionInvitation": ".mission_invitation",
    "MissionLayer": ".mission_layer",
    "MissionLayerType": ".mission_layer_type",
    "MissionRole": ".mission_role",
    "MissionRoleType": ".mission_role_type",
    "MissionSubscription": ".mission_subscription",
    "MissionTls": ".mission_tls",
    "NameEntries": ".name_entries",
    "NameEntry": ".name_entry",
    "Network": ".network",
    "Oauth": ".oauth",
    "OutboundGroupHopLimit": ".outbound_group_hop_limit",
    "OutgoingConnectionSummary": ".outgoing_connection_summary",
    "PluginInfo": ".plugin_info",
    "Plugins": ".plugins",
    "Point": ".point",
    "PrecisionModel": ".precision_model",
    "PredicateDataFeed": ".predicate_data_feed",
    "Priority": ".priority",
    "Profile": ".profile",
    "ProfileDirectory": ".profile_directory",
    "ProfileFile": ".profile_file",
    "Qos": ".qos",
    "Queue": ".queue",
    "RateLimitRule": ".rate_limit_rule",
    "ReadRateLimiter": ".read_rate_limiter",
    "RemoteContact": ".remote_contact",
    "RemoteSubscription": ".remote_subscription",
    "RemoteSubscriptionMetrics": ".remote_subscription_metrics",
    "Repeatable": ".repeatable",
    "RepeatableType": ".repeatable_type",
    "Repeater": ".repeater",
    "Repository": ".repository",
    "Resource": ".resource",
    "Scrubber": ".scrubber",
    "Security": ".security",
    "SecurityConfigInfo": ".security_config_info",
    "ServerConfig": ".server_config",
    "SimpleGroupWithUsersModel": ".simple_group_with_users_model",
    "SimpleUserGroupModel": ".simple_user_group_model",
    "Static": ".static",
    "Streamingbroker": ".streamingbroker",
    "Submission": ".submission",
    "Subscription": ".subscription",
    "SubscriptionInfo": ".subscription_info",
    "TakCert": ".tak_cert",
    "TakServerCaConfig": ".tak_server_ca_config",
    "TakUser": ".tak_user",
    "Thumbnail": ".thumbnail",
    "Tls": ".tls",
    "TokenResult": ".token_result",
    "Type": ".type",
    "Typefilter": ".typefilter",
    "UidDetails": ".uid_details",
    "UidInject": ".uid_inject",
    "UidResult": ".uid_result",
    "Urladd": ".urladd",
    "User": ".user",
    "UserConnectionType": ".user_connection_type",
    "UserGroups": ".user_groups",
    "UserPasswordModel": ".user_password_model",
    "UsernameModel": ".username_model",
    "V1Tls": ".v1tls",
    "Vbm": ".vbm",
    "VbmConfigurationModel": ".vbm_configuration_model",
    "VersionInfo": ".version_info",
    "VideoCollections": ".video_collections",
    "VideoConnection": ".video_connection",
    "Whitelist": ".whitelist",
    "Xmpp": ".xmpp",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "Announce",
    "ApiResponseAuthenticationConfigInfo",
    "ApiResponseBoolean",
    "ApiResponseCollectionGroup",
    "ApiResponseCollectionInjectorConfig",
    "ApiResponseCollectionMapLayer",
    "ApiResponseCollectionMapStringString",
    "ApiResponseCollectionPluginInfo",
    "ApiResponseCollectionString",
    "ApiResponseConnectionModifyResult",
    "ApiResponseConnectionStatus",
    "ApiResponseDataFeed",
    "ApiResponseDataFeedStats",
    "ApiResponseEntryIntegerInteger",
    "ApiResponseEntryIntegerIntegerData",
    "ApiResponseEntryStringString",
    "ApiResponseEntryStringStringData",
    "ApiResponseExternalMissionData",
    "ApiResponseFederate",
    "ApiResponseFederateMissionPerConnectionSettings",
    "ApiResponseFederationConfigInfo",
    "ApiResponseFederationOutgoing",
    "ApiResponseGroup",
    "ApiResponseInput",
    "ApiResponseInputMetric",
    "ApiResponseInteger",
    "ApiResponseListCertificateSummary",
    "ApiResponseListClientEndpoint",
    "ApiResponseListConnectionInfoSummary",
    "ApiResponseListCotSearch",
    "ApiResponseListDataFeed",
    "ApiResponseListDataFeedStats",
    "ApiResponseListEntryEntryStringStringString",
    "ApiResponseListEntryEntryStringStringStringDataItem",
    "ApiResponseListEntryEntryStringStringStringDataItemKey",
    "ApiResponseListEntryStringString",
    "ApiResponseListEntryStringStringDataItem",
    "ApiResponseListFederateCaGroupAssociation",
    "ApiResponseListFederateGroupAssociation",
    "ApiResponseListLogEntry",
    "ApiResponseListMission",
    "ApiResponseListMissionChange",
    "ApiResponseListMissionInvitation",
    "ApiResponseListMissionLayer",
    "ApiResponseListMissionSubscription",
    "ApiResponseListOutboundGroupHopLimit",
    "ApiResponseListProfile",
    "ApiResponseListProfileDirectory",
    "ApiResponseListProfileFile",
    "ApiResponseListRepeatable",
    "ApiResponseListResource",
    "ApiResponseListString",
    "ApiResponseListTakCert",
    "ApiResponseListTokenResult",
    "ApiResponseListUidResult",
    "ApiResponseLogEntry",
    "ApiResponseMapLayer",
    "ApiResponseMapStringCollectionString",
    "ApiResponseMapStringInteger",
    "ApiResponseMapStringString",
    "ApiResponseMessagingConfigInfo",
    "ApiResponseMission",
    "ApiResponseMissionArchiveConfig",
    "ApiResponseMissionLayer",
    "ApiResponseMissionRole",
    "ApiResponseMissionSubscription",
    "ApiResponseNavigableSetResource",
    "ApiResponsePredicateDataFeed",
    "ApiResponseProfile",
    "ApiResponseProfileFile",
    "ApiResponseQos",
    "ApiResponseSecurityConfigInfo",
    "ApiResponseServerConfig",
    "ApiResponseSetCopHierarchyNode",
    "ApiResponseSetInjectorConfig",
    "ApiResponseSetMission",
    "ApiResponseSetMissionChange",
    "ApiResponseSetMissionInvitation",
    "ApiResponseSetString",
    "ApiResponseSetSubscriptionInfo",
    "ApiResponseSortedSetFederate",
    "ApiResponseSortedSetInputMetric",
    "ApiResponseSortedSetLdapGroup",
    "ApiResponseSortedSetOutgoingConnectionSummary",
    "ApiResponseSortedSetRemoteContact",
    "ApiResponseSortedSetUser",
    "ApiResponseString",
    "ApiResponseSubscriptionInfo",
    "ApiResponseTakCert",
    "ApiResponseUserGroups",
    "Async",
    "Auth",
    "AuthServer",
    "AuthenticationConfigInfo",
    "BoundingBox",
    "Buffer",
    "CertificateConfig",
    "CertificateSigning",
    "CertificateSigningCa",
    "CertificateSummary",
    "Citrap",
    "Client",
    "ClientEndpoint",
    "Cluster",
    "Configuration",
    "Connection",
    "ConnectionInfo",
    "ConnectionInfoCaCert",
    "ConnectionInfoCaCertIssuerDn",
    "ConnectionInfoCaCertIssuerX500Principal",
    "ConnectionInfoCaCertPublicKey",
    "ConnectionInfoCaCertSubjectDn",
    "ConnectionInfoCaCertSubjectX500Principal",
    "ConnectionInfoCert",
    "ConnectionInfoCertIssuerDn",
    "ConnectionInfoCertIssuerX500Principal",
    "ConnectionInfoCertPublicKey",
    "ConnectionInfoCertSubjectDn",
    "ConnectionInfoCertSubjectX500Principal",
    "ConnectionInfoProcessedCount",
    "ConnectionInfoReadCount",
    "ConnectionInfoSummary",
    "ConnectionInfoSummaryConnectionStatusValue",
    "ConnectionModifyResult",
    "ConnectionStatus",
    "ConnectionStatusConnectionStatusValue",
    "Connector",
    "ContactApi",
    "Coordinate",
    "CoordinateSequence",
    "CoordinateSequenceFactory",
    "CopHierarchyNode",
    "CotSearch",
    "CotSearchStatus",
    "Crl",
    "DataFeed",
    "DataFeedAuth",
    "DataFeedStats",
    "DeliveryRateLimiter",
    "Dissemination",
    "Docs",
    "DosLimitRule",
    "DosRateLimiter",
    "Dropfilter",
    "Email",
    "Endpoint",
    "Envelope",
    "ExternalMissionData",
    "Federate",
    "FederateCa",
    "FederateCaGroupAssociation",
    "FederateCaGroupAssociationDirection",
    "FederateGroupAssociation",
    "FederateGroupAssociationDirection",
    "FederateMissionPerConnectionSettings",
    "Federation",
    "FederationConfigInfo",
    "FederationOutgoing",
    "FederationPort",
    "FederationServer",
    "FeedV2",
    "Ferry",
    "File",
    "FileConfigurationModel",
    "FileFilter",
    "Filter",
    "Flowtag",
    "Geocache",
    "Geometry",
    "GeometryFactory",
    "GeospatialFilter",
    "Group",
    "GroupDirection",
    "GroupMapping",
    "GroupNameModel",
    "GroupType",
    "Header",
    "Injectionfilter",
    "InjectorConfig",
    "Input",
    "InputAuth",
    "InputMetric",
    "LatestSa",
    "Ldap",
    "LdapGroup",
    "LdapLdapSecurityType",
    "LdapStyle",
    "Locate",
    "Location",
    "LogEntry",
    "Logging",
    "MapLayer",
    "MessagingConfigInfo",
    "MicrosoftCaConfig",
    "Mission",
    "MissionAddMapLayer",
    "MissionAddResource",
    "MissionAddString",
    "MissionArchiveConfig",
    "MissionChange",
    "MissionChangeType",
    "MissionContent",
    "MissionDisruptionTolerance",
    "MissionFeed",
    "MissionInvitation",
    "MissionLayer",
    "MissionLayerType",
    "MissionRole",
    "MissionRoleType",
    "MissionSubscription",
    "MissionTls",
    "NameEntries",
    "NameEntry",
    "Network",
    "Oauth",
    "OutboundGroupHopLimit",
    "OutgoingConnectionSummary",
    "PluginInfo",
    "Plugins",
    "Point",
    "PrecisionModel",
    "PredicateDataFeed",
    "Priority",
    "Profile",
    "ProfileDirectory",
    "ProfileFile",
    "Qos",
    "Queue",
    "RateLimitRule",
    "ReadRateLimiter",
    "RemoteContact",
    "RemoteSubscription",
    "RemoteSubscriptionMetrics",
    "Repeatable",
    "RepeatableType",
    "Repeater",
    "Repository",
    "Resource",
    "Scrubber",
    "Security",
    "SecurityConfigInfo",
    "ServerConfig",
    "SimpleGroupWithUsersModel",
    "SimpleUserGroupModel",
    "Static",
    "Streamingbroker",
    "Submission",
    "Subscription",
    "SubscriptionInfo",
    "TakCert",
    "TakServerCaConfig",
    "TakUser",
    "Thumbnail",
    "Tls",
    "TokenResult",
    "Type",
    "Typefilter",
    "UidDetails",
    "UidInject",
    "UidResult",
    "Urladd",
    "User",
    "UserConnectionType",
    "UserGroups",
    "UserPasswordModel",
    "UsernameModel",
    "V1Tls",
    "Vbm",
    "VbmConfigurationModel",
    "VersionInfo",
    "VideoCollections",
    "VideoConnection",
    "Whitelist",
    "Xmpp",
]
