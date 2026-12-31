



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .accessibility_profile import AccessibilityProfile
    from .activity_row import ActivityRow
    from .annotation import Annotation
    from .annotation_tag import AnnotationTag
    from .annotation_visibility import AnnotationVisibility
    from .app import App
    from .apps_page import AppsPage
    from .apps_page_meta import AppsPageMeta
    from .apps_page_meta_user_verdicts_value import AppsPageMetaUserVerdictsValue
    from .audit_bundle import AuditBundle
    from .backup_bundle import BackupBundle
    from .bulk_runner_status import BulkRunnerStatus
    from .bulk_runner_status_initiator import BulkRunnerStatusInitiator
    from .bulk_runner_status_summary import BulkRunnerStatusSummary
    from .change_entry import ChangeEntry
    from .change_entry_category import ChangeEntryCategory
    from .change_entry_policy_event import ChangeEntryPolicyEvent
    from .changelog_row import ChangelogRow
    from .changelog_row_source import ChangelogRowSource
    from .changelog_row_triggered_by import ChangelogRowTriggeredBy
    from .conflict_error_body import ConflictErrorBody
    from .conflict_error_body_code import ConflictErrorBodyCode
    from .deployment_diagnostics import DeploymentDiagnostics
    from .error import Error
    from .feature_flags_snapshot import FeatureFlagsSnapshot
    from .feature_flags_snapshot_value import FeatureFlagsSnapshotValue
    from .focus import Focus
    from .focus_audience import FocusAudience
    from .focus_workflow import FocusWorkflow
    from .health_response import HealthResponse
    from .health_response_status import HealthResponseStatus
    from .manual_app import ManualApp
    from .notification import Notification
    from .notification_prefs import NotificationPrefs
    from .notification_prefs_prefs import NotificationPrefsPrefs
    from .preferences import Preferences
    from .privacy_category import PrivacyCategory
    from .privacy_profile import PrivacyProfile
    from .privacy_type import PrivacyType
    from .ready_response import ReadyResponse
    from .ready_response_status import ReadyResponseStatus
    from .scrape_result import ScrapeResult
    from .scrape_result_errors_item import ScrapeResultErrorsItem
    from .search_result import SearchResult
    from .stats_response import StatsResponse
    from .tasks_active import TasksActive
    from .verdict import Verdict
    from .verdict_source import VerdictSource
    from .verdict_verdict import VerdictVerdict
_dynamic_imports: typing.Dict[str, str] = {
    "AccessibilityProfile": ".accessibility_profile",
    "ActivityRow": ".activity_row",
    "Annotation": ".annotation",
    "AnnotationTag": ".annotation_tag",
    "AnnotationVisibility": ".annotation_visibility",
    "App": ".app",
    "AppsPage": ".apps_page",
    "AppsPageMeta": ".apps_page_meta",
    "AppsPageMetaUserVerdictsValue": ".apps_page_meta_user_verdicts_value",
    "AuditBundle": ".audit_bundle",
    "BackupBundle": ".backup_bundle",
    "BulkRunnerStatus": ".bulk_runner_status",
    "BulkRunnerStatusInitiator": ".bulk_runner_status_initiator",
    "BulkRunnerStatusSummary": ".bulk_runner_status_summary",
    "ChangeEntry": ".change_entry",
    "ChangeEntryCategory": ".change_entry_category",
    "ChangeEntryPolicyEvent": ".change_entry_policy_event",
    "ChangelogRow": ".changelog_row",
    "ChangelogRowSource": ".changelog_row_source",
    "ChangelogRowTriggeredBy": ".changelog_row_triggered_by",
    "ConflictErrorBody": ".conflict_error_body",
    "ConflictErrorBodyCode": ".conflict_error_body_code",
    "DeploymentDiagnostics": ".deployment_diagnostics",
    "Error": ".error",
    "FeatureFlagsSnapshot": ".feature_flags_snapshot",
    "FeatureFlagsSnapshotValue": ".feature_flags_snapshot_value",
    "Focus": ".focus",
    "FocusAudience": ".focus_audience",
    "FocusWorkflow": ".focus_workflow",
    "HealthResponse": ".health_response",
    "HealthResponseStatus": ".health_response_status",
    "ManualApp": ".manual_app",
    "Notification": ".notification",
    "NotificationPrefs": ".notification_prefs",
    "NotificationPrefsPrefs": ".notification_prefs_prefs",
    "Preferences": ".preferences",
    "PrivacyCategory": ".privacy_category",
    "PrivacyProfile": ".privacy_profile",
    "PrivacyType": ".privacy_type",
    "ReadyResponse": ".ready_response",
    "ReadyResponseStatus": ".ready_response_status",
    "ScrapeResult": ".scrape_result",
    "ScrapeResultErrorsItem": ".scrape_result_errors_item",
    "SearchResult": ".search_result",
    "StatsResponse": ".stats_response",
    "TasksActive": ".tasks_active",
    "Verdict": ".verdict",
    "VerdictSource": ".verdict_source",
    "VerdictVerdict": ".verdict_verdict",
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
    "AccessibilityProfile",
    "ActivityRow",
    "Annotation",
    "AnnotationTag",
    "AnnotationVisibility",
    "App",
    "AppsPage",
    "AppsPageMeta",
    "AppsPageMetaUserVerdictsValue",
    "AuditBundle",
    "BackupBundle",
    "BulkRunnerStatus",
    "BulkRunnerStatusInitiator",
    "BulkRunnerStatusSummary",
    "ChangeEntry",
    "ChangeEntryCategory",
    "ChangeEntryPolicyEvent",
    "ChangelogRow",
    "ChangelogRowSource",
    "ChangelogRowTriggeredBy",
    "ConflictErrorBody",
    "ConflictErrorBodyCode",
    "DeploymentDiagnostics",
    "Error",
    "FeatureFlagsSnapshot",
    "FeatureFlagsSnapshotValue",
    "Focus",
    "FocusAudience",
    "FocusWorkflow",
    "HealthResponse",
    "HealthResponseStatus",
    "ManualApp",
    "Notification",
    "NotificationPrefs",
    "NotificationPrefsPrefs",
    "Preferences",
    "PrivacyCategory",
    "PrivacyProfile",
    "PrivacyType",
    "ReadyResponse",
    "ReadyResponseStatus",
    "ScrapeResult",
    "ScrapeResultErrorsItem",
    "SearchResult",
    "StatsResponse",
    "TasksActive",
    "Verdict",
    "VerdictSource",
    "VerdictVerdict",
]
