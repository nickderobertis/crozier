



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .activity import Activity
    from .activity_action import ActivityAction
    from .activity_collection import ActivityCollection
    from .activity_revisions_item import ActivityRevisionsItem
    from .activity_user import ActivityUser
    from .collections import Collections
    from .collections_group import CollectionsGroup
    from .comments import Comments
    from .comments_collection import CommentsCollection
    from .comments_user_created import CommentsUserCreated
    from .comments_user_updated import CommentsUserUpdated
    from .diff import Diff
    from .diff_diff import DiffDiff
    from .diff_diff_collections_item import DiffDiffCollectionsItem
    from .diff_diff_fields_item import DiffDiffFieldsItem
    from .diff_diff_relations_item import DiffDiffRelationsItem
    from .extensions import Extensions
    from .fields import Fields
    from .fields_group import FieldsGroup
    from .files import Files
    from .files_folder import FilesFolder
    from .files_modified_by import FilesModifiedBy
    from .files_uploaded_by import FilesUploadedBy
    from .flows import Flows
    from .flows_operation import FlowsOperation
    from .flows_operations_item import FlowsOperationsItem
    from .flows_status import FlowsStatus
    from .flows_user_created import FlowsUserCreated
    from .folders import Folders
    from .folders_parent import FoldersParent
    from .forbidden_error_body import ForbiddenErrorBody
    from .forbidden_error_body_error import ForbiddenErrorBodyError
    from .items_demo_collection import ItemsDemoCollection
    from .items_demo_collection_user_created import ItemsDemoCollectionUserCreated
    from .items_demo_collection_user_updated import ItemsDemoCollectionUserUpdated
    from .items_directus_sync_id_map import ItemsDirectusSyncIdMap
    from .not_found_error_body import NotFoundErrorBody
    from .not_found_error_body_error import NotFoundErrorBodyError
    from .operations import Operations
    from .operations_flow import OperationsFlow
    from .operations_reject import OperationsReject
    from .operations_resolve import OperationsResolve
    from .operations_user_created import OperationsUserCreated
    from .permissions import Permissions
    from .permissions_action import PermissionsAction
    from .presets import Presets
    from .presets_collection import PresetsCollection
    from .presets_role import PresetsRole
    from .presets_user import PresetsUser
    from .query import Query
    from .relations import Relations
    from .revisions import Revisions
    from .revisions_activity import RevisionsActivity
    from .revisions_collection import RevisionsCollection
    from .revisions_version import RevisionsVersion
    from .roles import Roles
    from .roles_children_item import RolesChildrenItem
    from .roles_parent import RolesParent
    from .roles_users_item import RolesUsersItem
    from .schema import Schema
    from .settings import Settings
    from .settings_public_background import SettingsPublicBackground
    from .settings_public_favicon import SettingsPublicFavicon
    from .settings_public_registration_role import SettingsPublicRegistrationRole
    from .settings_storage_asset_presets_item import SettingsStorageAssetPresetsItem
    from .settings_storage_asset_presets_item_fit import SettingsStorageAssetPresetsItemFit
    from .settings_storage_asset_presets_item_format import SettingsStorageAssetPresetsItemFormat
    from .settings_storage_asset_presets_item_transforms_item import SettingsStorageAssetPresetsItemTransformsItem
    from .settings_storage_asset_presets_item_transforms_item_arguments_item import (
        SettingsStorageAssetPresetsItemTransformsItemArgumentsItem,
    )
    from .settings_storage_asset_transform import SettingsStorageAssetTransform
    from .unauthorized_error_body import UnauthorizedErrorBody
    from .unauthorized_error_body_error import UnauthorizedErrorBodyError
    from .users import Users
    from .users_avatar import UsersAvatar
    from .users_role import UsersRole
    from .users_status import UsersStatus
    from .versions import Versions
    from .versions_collection import VersionsCollection
    from .versions_user_created import VersionsUserCreated
    from .versions_user_updated import VersionsUserUpdated
    from .webhooks import Webhooks
    from .webhooks_migrated_flow import WebhooksMigratedFlow
    from .x_metadata import XMetadata
_dynamic_imports: typing.Dict[str, str] = {
    "Activity": ".activity",
    "ActivityAction": ".activity_action",
    "ActivityCollection": ".activity_collection",
    "ActivityRevisionsItem": ".activity_revisions_item",
    "ActivityUser": ".activity_user",
    "Collections": ".collections",
    "CollectionsGroup": ".collections_group",
    "Comments": ".comments",
    "CommentsCollection": ".comments_collection",
    "CommentsUserCreated": ".comments_user_created",
    "CommentsUserUpdated": ".comments_user_updated",
    "Diff": ".diff",
    "DiffDiff": ".diff_diff",
    "DiffDiffCollectionsItem": ".diff_diff_collections_item",
    "DiffDiffFieldsItem": ".diff_diff_fields_item",
    "DiffDiffRelationsItem": ".diff_diff_relations_item",
    "Extensions": ".extensions",
    "Fields": ".fields",
    "FieldsGroup": ".fields_group",
    "Files": ".files",
    "FilesFolder": ".files_folder",
    "FilesModifiedBy": ".files_modified_by",
    "FilesUploadedBy": ".files_uploaded_by",
    "Flows": ".flows",
    "FlowsOperation": ".flows_operation",
    "FlowsOperationsItem": ".flows_operations_item",
    "FlowsStatus": ".flows_status",
    "FlowsUserCreated": ".flows_user_created",
    "Folders": ".folders",
    "FoldersParent": ".folders_parent",
    "ForbiddenErrorBody": ".forbidden_error_body",
    "ForbiddenErrorBodyError": ".forbidden_error_body_error",
    "ItemsDemoCollection": ".items_demo_collection",
    "ItemsDemoCollectionUserCreated": ".items_demo_collection_user_created",
    "ItemsDemoCollectionUserUpdated": ".items_demo_collection_user_updated",
    "ItemsDirectusSyncIdMap": ".items_directus_sync_id_map",
    "NotFoundErrorBody": ".not_found_error_body",
    "NotFoundErrorBodyError": ".not_found_error_body_error",
    "Operations": ".operations",
    "OperationsFlow": ".operations_flow",
    "OperationsReject": ".operations_reject",
    "OperationsResolve": ".operations_resolve",
    "OperationsUserCreated": ".operations_user_created",
    "Permissions": ".permissions",
    "PermissionsAction": ".permissions_action",
    "Presets": ".presets",
    "PresetsCollection": ".presets_collection",
    "PresetsRole": ".presets_role",
    "PresetsUser": ".presets_user",
    "Query": ".query",
    "Relations": ".relations",
    "Revisions": ".revisions",
    "RevisionsActivity": ".revisions_activity",
    "RevisionsCollection": ".revisions_collection",
    "RevisionsVersion": ".revisions_version",
    "Roles": ".roles",
    "RolesChildrenItem": ".roles_children_item",
    "RolesParent": ".roles_parent",
    "RolesUsersItem": ".roles_users_item",
    "Schema": ".schema",
    "Settings": ".settings",
    "SettingsPublicBackground": ".settings_public_background",
    "SettingsPublicFavicon": ".settings_public_favicon",
    "SettingsPublicRegistrationRole": ".settings_public_registration_role",
    "SettingsStorageAssetPresetsItem": ".settings_storage_asset_presets_item",
    "SettingsStorageAssetPresetsItemFit": ".settings_storage_asset_presets_item_fit",
    "SettingsStorageAssetPresetsItemFormat": ".settings_storage_asset_presets_item_format",
    "SettingsStorageAssetPresetsItemTransformsItem": ".settings_storage_asset_presets_item_transforms_item",
    "SettingsStorageAssetPresetsItemTransformsItemArgumentsItem": ".settings_storage_asset_presets_item_transforms_item_arguments_item",
    "SettingsStorageAssetTransform": ".settings_storage_asset_transform",
    "UnauthorizedErrorBody": ".unauthorized_error_body",
    "UnauthorizedErrorBodyError": ".unauthorized_error_body_error",
    "Users": ".users",
    "UsersAvatar": ".users_avatar",
    "UsersRole": ".users_role",
    "UsersStatus": ".users_status",
    "Versions": ".versions",
    "VersionsCollection": ".versions_collection",
    "VersionsUserCreated": ".versions_user_created",
    "VersionsUserUpdated": ".versions_user_updated",
    "Webhooks": ".webhooks",
    "WebhooksMigratedFlow": ".webhooks_migrated_flow",
    "XMetadata": ".x_metadata",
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
    "Activity",
    "ActivityAction",
    "ActivityCollection",
    "ActivityRevisionsItem",
    "ActivityUser",
    "Collections",
    "CollectionsGroup",
    "Comments",
    "CommentsCollection",
    "CommentsUserCreated",
    "CommentsUserUpdated",
    "Diff",
    "DiffDiff",
    "DiffDiffCollectionsItem",
    "DiffDiffFieldsItem",
    "DiffDiffRelationsItem",
    "Extensions",
    "Fields",
    "FieldsGroup",
    "Files",
    "FilesFolder",
    "FilesModifiedBy",
    "FilesUploadedBy",
    "Flows",
    "FlowsOperation",
    "FlowsOperationsItem",
    "FlowsStatus",
    "FlowsUserCreated",
    "Folders",
    "FoldersParent",
    "ForbiddenErrorBody",
    "ForbiddenErrorBodyError",
    "ItemsDemoCollection",
    "ItemsDemoCollectionUserCreated",
    "ItemsDemoCollectionUserUpdated",
    "ItemsDirectusSyncIdMap",
    "NotFoundErrorBody",
    "NotFoundErrorBodyError",
    "Operations",
    "OperationsFlow",
    "OperationsReject",
    "OperationsResolve",
    "OperationsUserCreated",
    "Permissions",
    "PermissionsAction",
    "Presets",
    "PresetsCollection",
    "PresetsRole",
    "PresetsUser",
    "Query",
    "Relations",
    "Revisions",
    "RevisionsActivity",
    "RevisionsCollection",
    "RevisionsVersion",
    "Roles",
    "RolesChildrenItem",
    "RolesParent",
    "RolesUsersItem",
    "Schema",
    "Settings",
    "SettingsPublicBackground",
    "SettingsPublicFavicon",
    "SettingsPublicRegistrationRole",
    "SettingsStorageAssetPresetsItem",
    "SettingsStorageAssetPresetsItemFit",
    "SettingsStorageAssetPresetsItemFormat",
    "SettingsStorageAssetPresetsItemTransformsItem",
    "SettingsStorageAssetPresetsItemTransformsItemArgumentsItem",
    "SettingsStorageAssetTransform",
    "UnauthorizedErrorBody",
    "UnauthorizedErrorBodyError",
    "Users",
    "UsersAvatar",
    "UsersRole",
    "UsersStatus",
    "Versions",
    "VersionsCollection",
    "VersionsUserCreated",
    "VersionsUserUpdated",
    "Webhooks",
    "WebhooksMigratedFlow",
    "XMetadata",
]
