



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .admin import Admin
    from .admin_filters import AdminFilters
    from .admin_permissions import AdminPermissions
    from .admin_profile import AdminProfile
    from .admin_totp_config import AdminTotpConfig
    from .api_key import ApiKey
    from .api_key_scope import ApiKeyScope
    from .api_response import ApiResponse
    from .azure_blob_fs_config import AzureBlobFsConfig
    from .azure_blob_fs_config_access_tier import AzureBlobFsConfigAccessTier
    from .backup_data import BackupData
    from .ban_status import BanStatus
    from .bandwidth_limit import BandwidthLimit
    from .base_totp_config import BaseTotpConfig
    from .base_virtual_folder import BaseVirtualFolder
    from .connection_status import ConnectionStatus
    from .connection_status_protocol import ConnectionStatusProtocol
    from .crypt_fs_config import CryptFsConfig
    from .data_provider_status import DataProviderStatus
    from .defender_entry import DefenderEntry
    from .dir_entry import DirEntry
    from .dir_permissions import DirPermissions
    from .event_protocols import EventProtocols
    from .filesystem_config import FilesystemConfig
    from .folder_quota_scan import FolderQuotaScan
    from .folder_retention import FolderRetention
    from .fs_event import FsEvent
    from .fs_event_action import FsEventAction
    from .fs_event_status import FsEventStatus
    from .fs_providers import FsProviders
    from .ftp_passive_port_range import FtpPassivePortRange
    from .ftp_service_status import FtpServiceStatus
    from .ftpd_binding import FtpdBinding
    from .gcs_config import GcsConfig
    from .hooks_filter import HooksFilter
    from .login_methods import LoginMethods
    from .metadata_check import MetadataCheck
    from .mfa_protocols import MfaProtocols
    from .mfa_status import MfaStatus
    from .patterns_filter import PatternsFilter
    from .permission import Permission
    from .provider_event import ProviderEvent
    from .provider_event_action import ProviderEventAction
    from .provider_event_object_type import ProviderEventObjectType
    from .pwd_change import PwdChange
    from .quota_scan import QuotaScan
    from .quota_usage import QuotaUsage
    from .recovery_code import RecoveryCode
    from .retention_check import RetentionCheck
    from .retention_check_notification import RetentionCheckNotification
    from .s3config import S3Config
    from .score_status import ScoreStatus
    from .secret import Secret
    from .secret_status import SecretStatus
    from .services_status import ServicesStatus
    from .services_status_defender import ServicesStatusDefender
    from .sftp_fs_config import SftpFsConfig
    from .share import Share
    from .share_scope import ShareScope
    from .ssh_binding import SshBinding
    from .ssh_host_key import SshHostKey
    from .ssh_service_status import SshServiceStatus
    from .supported_protocols import SupportedProtocols
    from .token import Token
    from .totp_config import TotpConfig
    from .totph_mac_algo import TotphMacAlgo
    from .transfer import Transfer
    from .transfer_operation_type import TransferOperationType
    from .user import User
    from .user_filters import UserFilters
    from .user_filters_tls_username import UserFiltersTlsUsername
    from .user_profile import UserProfile
    from .user_totp_config import UserTotpConfig
    from .user_type import UserType
    from .version_info import VersionInfo
    from .virtual_folder import VirtualFolder
    from .web_client_options import WebClientOptions
    from .web_dav_binding import WebDavBinding
    from .web_dav_service_status import WebDavServiceStatus
_dynamic_imports: typing.Dict[str, str] = {
    "Admin": ".admin",
    "AdminFilters": ".admin_filters",
    "AdminPermissions": ".admin_permissions",
    "AdminProfile": ".admin_profile",
    "AdminTotpConfig": ".admin_totp_config",
    "ApiKey": ".api_key",
    "ApiKeyScope": ".api_key_scope",
    "ApiResponse": ".api_response",
    "AzureBlobFsConfig": ".azure_blob_fs_config",
    "AzureBlobFsConfigAccessTier": ".azure_blob_fs_config_access_tier",
    "BackupData": ".backup_data",
    "BanStatus": ".ban_status",
    "BandwidthLimit": ".bandwidth_limit",
    "BaseTotpConfig": ".base_totp_config",
    "BaseVirtualFolder": ".base_virtual_folder",
    "ConnectionStatus": ".connection_status",
    "ConnectionStatusProtocol": ".connection_status_protocol",
    "CryptFsConfig": ".crypt_fs_config",
    "DataProviderStatus": ".data_provider_status",
    "DefenderEntry": ".defender_entry",
    "DirEntry": ".dir_entry",
    "DirPermissions": ".dir_permissions",
    "EventProtocols": ".event_protocols",
    "FilesystemConfig": ".filesystem_config",
    "FolderQuotaScan": ".folder_quota_scan",
    "FolderRetention": ".folder_retention",
    "FsEvent": ".fs_event",
    "FsEventAction": ".fs_event_action",
    "FsEventStatus": ".fs_event_status",
    "FsProviders": ".fs_providers",
    "FtpPassivePortRange": ".ftp_passive_port_range",
    "FtpServiceStatus": ".ftp_service_status",
    "FtpdBinding": ".ftpd_binding",
    "GcsConfig": ".gcs_config",
    "HooksFilter": ".hooks_filter",
    "LoginMethods": ".login_methods",
    "MetadataCheck": ".metadata_check",
    "MfaProtocols": ".mfa_protocols",
    "MfaStatus": ".mfa_status",
    "PatternsFilter": ".patterns_filter",
    "Permission": ".permission",
    "ProviderEvent": ".provider_event",
    "ProviderEventAction": ".provider_event_action",
    "ProviderEventObjectType": ".provider_event_object_type",
    "PwdChange": ".pwd_change",
    "QuotaScan": ".quota_scan",
    "QuotaUsage": ".quota_usage",
    "RecoveryCode": ".recovery_code",
    "RetentionCheck": ".retention_check",
    "RetentionCheckNotification": ".retention_check_notification",
    "S3Config": ".s3config",
    "ScoreStatus": ".score_status",
    "Secret": ".secret",
    "SecretStatus": ".secret_status",
    "ServicesStatus": ".services_status",
    "ServicesStatusDefender": ".services_status_defender",
    "SftpFsConfig": ".sftp_fs_config",
    "Share": ".share",
    "ShareScope": ".share_scope",
    "SshBinding": ".ssh_binding",
    "SshHostKey": ".ssh_host_key",
    "SshServiceStatus": ".ssh_service_status",
    "SupportedProtocols": ".supported_protocols",
    "Token": ".token",
    "TotpConfig": ".totp_config",
    "TotphMacAlgo": ".totph_mac_algo",
    "Transfer": ".transfer",
    "TransferOperationType": ".transfer_operation_type",
    "User": ".user",
    "UserFilters": ".user_filters",
    "UserFiltersTlsUsername": ".user_filters_tls_username",
    "UserProfile": ".user_profile",
    "UserTotpConfig": ".user_totp_config",
    "UserType": ".user_type",
    "VersionInfo": ".version_info",
    "VirtualFolder": ".virtual_folder",
    "WebClientOptions": ".web_client_options",
    "WebDavBinding": ".web_dav_binding",
    "WebDavServiceStatus": ".web_dav_service_status",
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
    "Admin",
    "AdminFilters",
    "AdminPermissions",
    "AdminProfile",
    "AdminTotpConfig",
    "ApiKey",
    "ApiKeyScope",
    "ApiResponse",
    "AzureBlobFsConfig",
    "AzureBlobFsConfigAccessTier",
    "BackupData",
    "BanStatus",
    "BandwidthLimit",
    "BaseTotpConfig",
    "BaseVirtualFolder",
    "ConnectionStatus",
    "ConnectionStatusProtocol",
    "CryptFsConfig",
    "DataProviderStatus",
    "DefenderEntry",
    "DirEntry",
    "DirPermissions",
    "EventProtocols",
    "FilesystemConfig",
    "FolderQuotaScan",
    "FolderRetention",
    "FsEvent",
    "FsEventAction",
    "FsEventStatus",
    "FsProviders",
    "FtpPassivePortRange",
    "FtpServiceStatus",
    "FtpdBinding",
    "GcsConfig",
    "HooksFilter",
    "LoginMethods",
    "MetadataCheck",
    "MfaProtocols",
    "MfaStatus",
    "PatternsFilter",
    "Permission",
    "ProviderEvent",
    "ProviderEventAction",
    "ProviderEventObjectType",
    "PwdChange",
    "QuotaScan",
    "QuotaUsage",
    "RecoveryCode",
    "RetentionCheck",
    "RetentionCheckNotification",
    "S3Config",
    "ScoreStatus",
    "Secret",
    "SecretStatus",
    "ServicesStatus",
    "ServicesStatusDefender",
    "SftpFsConfig",
    "Share",
    "ShareScope",
    "SshBinding",
    "SshHostKey",
    "SshServiceStatus",
    "SupportedProtocols",
    "Token",
    "TotpConfig",
    "TotphMacAlgo",
    "Transfer",
    "TransferOperationType",
    "User",
    "UserFilters",
    "UserFiltersTlsUsername",
    "UserProfile",
    "UserTotpConfig",
    "UserType",
    "VersionInfo",
    "VirtualFolder",
    "WebClientOptions",
    "WebDavBinding",
    "WebDavServiceStatus",
]
