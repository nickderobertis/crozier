



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .app_access import AppAccess
    from .app_access_actions_item import AppAccessActionsItem
    from .app_access_limits import AppAccessLimits
    from .app_access_organization import AppAccessOrganization
    from .app_access_password import AppAccessPassword
    from .app_access_person import AppAccessPerson
    from .app_access_person_person import AppAccessPersonPerson
    from .app_access_person_role import AppAccessPersonRole
    from .app_access_person_state import AppAccessPersonState
    from .app_invites import AppInvites
    from .app_invites_skipped_item import AppInvitesSkippedItem
    from .app_invites_skipped_item_reason import AppInvitesSkippedItemReason
    from .applied_agent import AppliedAgent
    from .applied_agent_agent import AppliedAgentAgent
    from .bookmarks import Bookmarks
    from .checkout import Checkout
    from .data_places import DataPlaces
    from .data_preferences import DataPreferences
    from .data_preferences_zero_retention_by import DataPreferencesZeroRetentionBy
    from .device import Device
    from .device_folders_item import DeviceFoldersItem
    from .device_isolation import DeviceIsolation
    from .device_network import DeviceNetwork
    from .device_network_mode import DeviceNetworkMode
    from .device_status import DeviceStatus
    from .effort_auto import EffortAuto
    from .effort_auto_reads import EffortAutoReads
    from .effort_auto_retention import EffortAutoRetention
    from .effort_level import EffortLevel
    from .effort_level_id import EffortLevelId
    from .effort_level_retention import EffortLevelRetention
    from .effort_levels import EffortLevels
    from .effort_levels_zero_retention_by import EffortLevelsZeroRetentionBy
    from .effort_model import EffortModel
    from .effort_model_charge import EffortModelCharge
    from .effort_model_retention import EffortModelRetention
    from .environments_context import EnvironmentsContext
    from .environments_context_tenant import EnvironmentsContextTenant
    from .error import Error
    from .error_error import ErrorError
    from .forecast import Forecast
    from .forecast_day import ForecastDay
    from .forecast_item import ForecastItem
    from .forecast_item_day import ForecastItemDay
    from .forecast_item_fires_on import ForecastItemFiresOn
    from .forecast_item_half import ForecastItemHalf
    from .forecast_skipping import ForecastSkipping
    from .forecast_skipping_why import ForecastSkippingWhy
    from .free_searches import FreeSearches
    from .free_turns import FreeTurns
    from .instructions import Instructions
    from .memory import Memory
    from .memory_change import MemoryChange
    from .memory_change_scope import MemoryChangeScope
    from .memory_change_type import MemoryChangeType
    from .memory_forgotten_list import MemoryForgottenList
    from .memory_forgotten_list_forgotten_item import MemoryForgottenListForgottenItem
    from .memory_forgotten_list_forgotten_item_scope import MemoryForgottenListForgottenItemScope
    from .memory_imported import MemoryImported
    from .memory_list import MemoryList
    from .memory_list_limits import MemoryListLimits
    from .memory_list_projects_item import MemoryListProjectsItem
    from .memory_scope import MemoryScope
    from .memory_settings import MemorySettings
    from .memory_settings_changed import MemorySettingsChanged
    from .memory_settings_changed_review import MemorySettingsChangedReview
    from .memory_settings_review import MemorySettingsReview
    from .memory_type import MemoryType
    from .model_data_terms import ModelDataTerms
    from .model_terms import ModelTerms
    from .model_terms_retention import ModelTermsRetention
    from .network import Network
    from .network_managed_by import NetworkManagedBy
    from .network_mode import NetworkMode
    from .next_grant import NextGrant
    from .next_turn import NextTurn
    from .next_turn_charge import NextTurnCharge
    from .pins import Pins
    from .place import Place
    from .preferences import Preferences
    from .price import Price
    from .profile import Profile
    from .project import Project
    from .project_actions_item import ProjectActionsItem
    from .project_app import ProjectApp
    from .project_owner import ProjectOwner
    from .project_owner_kind import ProjectOwnerKind
    from .reserved_folder import ReservedFolder
    from .reserved_folder_children import ReservedFolderChildren
    from .reserved_folder_readers import ReservedFolderReaders
    from .reserved_folders import ReservedFolders
    from .run import Run
    from .run_change import RunChange
    from .run_change_held import RunChangeHeld
    from .run_change_kind import RunChangeKind
    from .run_change_state import RunChangeState
    from .run_counts import RunCounts
    from .run_decision import RunDecision
    from .run_kind import RunKind
    from .run_list import RunList
    from .run_review import RunReview
    from .run_scope import RunScope
    from .run_state import RunState
    from .run_undone import RunUndone
    from .serving_provider import ServingProvider
    from .serving_provider_retention import ServingProviderRetention
    from .share import Share
    from .share_audience import ShareAudience
    from .share_reason import ShareReason
    from .share_state import ShareState
    from .sharing import Sharing
    from .sharing_managed_by import SharingManagedBy
    from .sharing_mode import SharingMode
    from .spend import Spend
    from .spend_day import SpendDay
    from .top_up import TopUp
    from .trigger_inlet import TriggerInlet
    from .trigger_inlet_kind import TriggerInletKind
    from .wallet import Wallet
    from .wallet_state import WalletState
_dynamic_imports: typing.Dict[str, str] = {
    "AppAccess": ".app_access",
    "AppAccessActionsItem": ".app_access_actions_item",
    "AppAccessLimits": ".app_access_limits",
    "AppAccessOrganization": ".app_access_organization",
    "AppAccessPassword": ".app_access_password",
    "AppAccessPerson": ".app_access_person",
    "AppAccessPersonPerson": ".app_access_person_person",
    "AppAccessPersonRole": ".app_access_person_role",
    "AppAccessPersonState": ".app_access_person_state",
    "AppInvites": ".app_invites",
    "AppInvitesSkippedItem": ".app_invites_skipped_item",
    "AppInvitesSkippedItemReason": ".app_invites_skipped_item_reason",
    "AppliedAgent": ".applied_agent",
    "AppliedAgentAgent": ".applied_agent_agent",
    "Bookmarks": ".bookmarks",
    "Checkout": ".checkout",
    "DataPlaces": ".data_places",
    "DataPreferences": ".data_preferences",
    "DataPreferencesZeroRetentionBy": ".data_preferences_zero_retention_by",
    "Device": ".device",
    "DeviceFoldersItem": ".device_folders_item",
    "DeviceIsolation": ".device_isolation",
    "DeviceNetwork": ".device_network",
    "DeviceNetworkMode": ".device_network_mode",
    "DeviceStatus": ".device_status",
    "EffortAuto": ".effort_auto",
    "EffortAutoReads": ".effort_auto_reads",
    "EffortAutoRetention": ".effort_auto_retention",
    "EffortLevel": ".effort_level",
    "EffortLevelId": ".effort_level_id",
    "EffortLevelRetention": ".effort_level_retention",
    "EffortLevels": ".effort_levels",
    "EffortLevelsZeroRetentionBy": ".effort_levels_zero_retention_by",
    "EffortModel": ".effort_model",
    "EffortModelCharge": ".effort_model_charge",
    "EffortModelRetention": ".effort_model_retention",
    "EnvironmentsContext": ".environments_context",
    "EnvironmentsContextTenant": ".environments_context_tenant",
    "Error": ".error",
    "ErrorError": ".error_error",
    "Forecast": ".forecast",
    "ForecastDay": ".forecast_day",
    "ForecastItem": ".forecast_item",
    "ForecastItemDay": ".forecast_item_day",
    "ForecastItemFiresOn": ".forecast_item_fires_on",
    "ForecastItemHalf": ".forecast_item_half",
    "ForecastSkipping": ".forecast_skipping",
    "ForecastSkippingWhy": ".forecast_skipping_why",
    "FreeSearches": ".free_searches",
    "FreeTurns": ".free_turns",
    "Instructions": ".instructions",
    "Memory": ".memory",
    "MemoryChange": ".memory_change",
    "MemoryChangeScope": ".memory_change_scope",
    "MemoryChangeType": ".memory_change_type",
    "MemoryForgottenList": ".memory_forgotten_list",
    "MemoryForgottenListForgottenItem": ".memory_forgotten_list_forgotten_item",
    "MemoryForgottenListForgottenItemScope": ".memory_forgotten_list_forgotten_item_scope",
    "MemoryImported": ".memory_imported",
    "MemoryList": ".memory_list",
    "MemoryListLimits": ".memory_list_limits",
    "MemoryListProjectsItem": ".memory_list_projects_item",
    "MemoryScope": ".memory_scope",
    "MemorySettings": ".memory_settings",
    "MemorySettingsChanged": ".memory_settings_changed",
    "MemorySettingsChangedReview": ".memory_settings_changed_review",
    "MemorySettingsReview": ".memory_settings_review",
    "MemoryType": ".memory_type",
    "ModelDataTerms": ".model_data_terms",
    "ModelTerms": ".model_terms",
    "ModelTermsRetention": ".model_terms_retention",
    "Network": ".network",
    "NetworkManagedBy": ".network_managed_by",
    "NetworkMode": ".network_mode",
    "NextGrant": ".next_grant",
    "NextTurn": ".next_turn",
    "NextTurnCharge": ".next_turn_charge",
    "Pins": ".pins",
    "Place": ".place",
    "Preferences": ".preferences",
    "Price": ".price",
    "Profile": ".profile",
    "Project": ".project",
    "ProjectActionsItem": ".project_actions_item",
    "ProjectApp": ".project_app",
    "ProjectOwner": ".project_owner",
    "ProjectOwnerKind": ".project_owner_kind",
    "ReservedFolder": ".reserved_folder",
    "ReservedFolderChildren": ".reserved_folder_children",
    "ReservedFolderReaders": ".reserved_folder_readers",
    "ReservedFolders": ".reserved_folders",
    "Run": ".run",
    "RunChange": ".run_change",
    "RunChangeHeld": ".run_change_held",
    "RunChangeKind": ".run_change_kind",
    "RunChangeState": ".run_change_state",
    "RunCounts": ".run_counts",
    "RunDecision": ".run_decision",
    "RunKind": ".run_kind",
    "RunList": ".run_list",
    "RunReview": ".run_review",
    "RunScope": ".run_scope",
    "RunState": ".run_state",
    "RunUndone": ".run_undone",
    "ServingProvider": ".serving_provider",
    "ServingProviderRetention": ".serving_provider_retention",
    "Share": ".share",
    "ShareAudience": ".share_audience",
    "ShareReason": ".share_reason",
    "ShareState": ".share_state",
    "Sharing": ".sharing",
    "SharingManagedBy": ".sharing_managed_by",
    "SharingMode": ".sharing_mode",
    "Spend": ".spend",
    "SpendDay": ".spend_day",
    "TopUp": ".top_up",
    "TriggerInlet": ".trigger_inlet",
    "TriggerInletKind": ".trigger_inlet_kind",
    "Wallet": ".wallet",
    "WalletState": ".wallet_state",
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
    "AppAccess",
    "AppAccessActionsItem",
    "AppAccessLimits",
    "AppAccessOrganization",
    "AppAccessPassword",
    "AppAccessPerson",
    "AppAccessPersonPerson",
    "AppAccessPersonRole",
    "AppAccessPersonState",
    "AppInvites",
    "AppInvitesSkippedItem",
    "AppInvitesSkippedItemReason",
    "AppliedAgent",
    "AppliedAgentAgent",
    "Bookmarks",
    "Checkout",
    "DataPlaces",
    "DataPreferences",
    "DataPreferencesZeroRetentionBy",
    "Device",
    "DeviceFoldersItem",
    "DeviceIsolation",
    "DeviceNetwork",
    "DeviceNetworkMode",
    "DeviceStatus",
    "EffortAuto",
    "EffortAutoReads",
    "EffortAutoRetention",
    "EffortLevel",
    "EffortLevelId",
    "EffortLevelRetention",
    "EffortLevels",
    "EffortLevelsZeroRetentionBy",
    "EffortModel",
    "EffortModelCharge",
    "EffortModelRetention",
    "EnvironmentsContext",
    "EnvironmentsContextTenant",
    "Error",
    "ErrorError",
    "Forecast",
    "ForecastDay",
    "ForecastItem",
    "ForecastItemDay",
    "ForecastItemFiresOn",
    "ForecastItemHalf",
    "ForecastSkipping",
    "ForecastSkippingWhy",
    "FreeSearches",
    "FreeTurns",
    "Instructions",
    "Memory",
    "MemoryChange",
    "MemoryChangeScope",
    "MemoryChangeType",
    "MemoryForgottenList",
    "MemoryForgottenListForgottenItem",
    "MemoryForgottenListForgottenItemScope",
    "MemoryImported",
    "MemoryList",
    "MemoryListLimits",
    "MemoryListProjectsItem",
    "MemoryScope",
    "MemorySettings",
    "MemorySettingsChanged",
    "MemorySettingsChangedReview",
    "MemorySettingsReview",
    "MemoryType",
    "ModelDataTerms",
    "ModelTerms",
    "ModelTermsRetention",
    "Network",
    "NetworkManagedBy",
    "NetworkMode",
    "NextGrant",
    "NextTurn",
    "NextTurnCharge",
    "Pins",
    "Place",
    "Preferences",
    "Price",
    "Profile",
    "Project",
    "ProjectActionsItem",
    "ProjectApp",
    "ProjectOwner",
    "ProjectOwnerKind",
    "ReservedFolder",
    "ReservedFolderChildren",
    "ReservedFolderReaders",
    "ReservedFolders",
    "Run",
    "RunChange",
    "RunChangeHeld",
    "RunChangeKind",
    "RunChangeState",
    "RunCounts",
    "RunDecision",
    "RunKind",
    "RunList",
    "RunReview",
    "RunScope",
    "RunState",
    "RunUndone",
    "ServingProvider",
    "ServingProviderRetention",
    "Share",
    "ShareAudience",
    "ShareReason",
    "ShareState",
    "Sharing",
    "SharingManagedBy",
    "SharingMode",
    "Spend",
    "SpendDay",
    "TopUp",
    "TriggerInlet",
    "TriggerInletKind",
    "Wallet",
    "WalletState",
]
