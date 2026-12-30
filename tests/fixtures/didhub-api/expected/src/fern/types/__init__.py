



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .admin_overview_response import AdminOverviewResponse
    from .affiliation import Affiliation
    from .affiliation_member import AffiliationMember
    from .alter import Alter
    from .alter_birthday import AlterBirthday
    from .api_error_response import ApiErrorResponse
    from .audit_log_entry import AuditLogEntry
    from .bulk_instance_settings_response import BulkInstanceSettingsResponse
    from .bulk_response import BulkResponse
    from .bulk_response_deleted import BulkResponseDeleted
    from .create_affiliation_request import CreateAffiliationRequest
    from .create_alter_request import CreateAlterRequest
    from .create_relationship_request import CreateRelationshipRequest
    from .create_user_request import CreateUserRequest
    from .database_query_response import DatabaseQueryResponse
    from .delete_alter_image_response import DeleteAlterImageResponse
    from .family_tree_node import FamilyTreeNode
    from .family_tree_response import FamilyTreeResponse
    from .file_metadata import FileMetadata
    from .file_metadata_batch import FileMetadataBatch
    from .file_metadata_batch_item import FileMetadataBatchItem
    from .instance_setting import InstanceSetting
    from .instance_settings_response import InstanceSettingsResponse
    from .job_run import JobRun
    from .logging_config import LoggingConfig
    from .paginated_affiliation_response import PaginatedAffiliationResponse
    from .paginated_alter_response import PaginatedAlterResponse
    from .paginated_audit_log_response import PaginatedAuditLogResponse
    from .paginated_job_run_response import PaginatedJobRunResponse
    from .paginated_relationship_response import PaginatedRelationshipResponse
    from .paginated_subsystem_response import PaginatedSubsystemResponse
    from .paginated_users_response import PaginatedUsersResponse
    from .pagination import Pagination
    from .profile import Profile
    from .relationship import Relationship
    from .reorder_alter_images_response import ReorderAlterImagesResponse
    from .subsystem import Subsystem
    from .subsystem_member import SubsystemMember
    from .subsystem_member_request import SubsystemMemberRequest
    from .system_request import SystemRequest
    from .system_request_list_response import SystemRequestListResponse
    from .system_request_status import SystemRequestStatus
    from .update_check_response import UpdateCheckResponse
    from .update_run_response import UpdateRunResponse
    from .upload import Upload
    from .upload_directory_reload_response import UploadDirectoryReloadResponse
    from .upload_list_response import UploadListResponse
    from .upload_sigil_response import UploadSigilResponse
    from .user import User
_dynamic_imports: typing.Dict[str, str] = {
    "AdminOverviewResponse": ".admin_overview_response",
    "Affiliation": ".affiliation",
    "AffiliationMember": ".affiliation_member",
    "Alter": ".alter",
    "AlterBirthday": ".alter_birthday",
    "ApiErrorResponse": ".api_error_response",
    "AuditLogEntry": ".audit_log_entry",
    "BulkInstanceSettingsResponse": ".bulk_instance_settings_response",
    "BulkResponse": ".bulk_response",
    "BulkResponseDeleted": ".bulk_response_deleted",
    "CreateAffiliationRequest": ".create_affiliation_request",
    "CreateAlterRequest": ".create_alter_request",
    "CreateRelationshipRequest": ".create_relationship_request",
    "CreateUserRequest": ".create_user_request",
    "DatabaseQueryResponse": ".database_query_response",
    "DeleteAlterImageResponse": ".delete_alter_image_response",
    "FamilyTreeNode": ".family_tree_node",
    "FamilyTreeResponse": ".family_tree_response",
    "FileMetadata": ".file_metadata",
    "FileMetadataBatch": ".file_metadata_batch",
    "FileMetadataBatchItem": ".file_metadata_batch_item",
    "InstanceSetting": ".instance_setting",
    "InstanceSettingsResponse": ".instance_settings_response",
    "JobRun": ".job_run",
    "LoggingConfig": ".logging_config",
    "PaginatedAffiliationResponse": ".paginated_affiliation_response",
    "PaginatedAlterResponse": ".paginated_alter_response",
    "PaginatedAuditLogResponse": ".paginated_audit_log_response",
    "PaginatedJobRunResponse": ".paginated_job_run_response",
    "PaginatedRelationshipResponse": ".paginated_relationship_response",
    "PaginatedSubsystemResponse": ".paginated_subsystem_response",
    "PaginatedUsersResponse": ".paginated_users_response",
    "Pagination": ".pagination",
    "Profile": ".profile",
    "Relationship": ".relationship",
    "ReorderAlterImagesResponse": ".reorder_alter_images_response",
    "Subsystem": ".subsystem",
    "SubsystemMember": ".subsystem_member",
    "SubsystemMemberRequest": ".subsystem_member_request",
    "SystemRequest": ".system_request",
    "SystemRequestListResponse": ".system_request_list_response",
    "SystemRequestStatus": ".system_request_status",
    "UpdateCheckResponse": ".update_check_response",
    "UpdateRunResponse": ".update_run_response",
    "Upload": ".upload",
    "UploadDirectoryReloadResponse": ".upload_directory_reload_response",
    "UploadListResponse": ".upload_list_response",
    "UploadSigilResponse": ".upload_sigil_response",
    "User": ".user",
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
    "AdminOverviewResponse",
    "Affiliation",
    "AffiliationMember",
    "Alter",
    "AlterBirthday",
    "ApiErrorResponse",
    "AuditLogEntry",
    "BulkInstanceSettingsResponse",
    "BulkResponse",
    "BulkResponseDeleted",
    "CreateAffiliationRequest",
    "CreateAlterRequest",
    "CreateRelationshipRequest",
    "CreateUserRequest",
    "DatabaseQueryResponse",
    "DeleteAlterImageResponse",
    "FamilyTreeNode",
    "FamilyTreeResponse",
    "FileMetadata",
    "FileMetadataBatch",
    "FileMetadataBatchItem",
    "InstanceSetting",
    "InstanceSettingsResponse",
    "JobRun",
    "LoggingConfig",
    "PaginatedAffiliationResponse",
    "PaginatedAlterResponse",
    "PaginatedAuditLogResponse",
    "PaginatedJobRunResponse",
    "PaginatedRelationshipResponse",
    "PaginatedSubsystemResponse",
    "PaginatedUsersResponse",
    "Pagination",
    "Profile",
    "Relationship",
    "ReorderAlterImagesResponse",
    "Subsystem",
    "SubsystemMember",
    "SubsystemMemberRequest",
    "SystemRequest",
    "SystemRequestListResponse",
    "SystemRequestStatus",
    "UpdateCheckResponse",
    "UpdateRunResponse",
    "Upload",
    "UploadDirectoryReloadResponse",
    "UploadListResponse",
    "UploadSigilResponse",
    "User",
]
