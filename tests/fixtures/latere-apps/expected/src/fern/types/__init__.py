



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .admin_app import AdminApp
    from .admin_owner import AdminOwner
    from .admin_owner_kind import AdminOwnerKind
    from .app import App
    from .app_actions_item import AppActionsItem
    from .app_cluster import AppCluster
    from .app_deleting import AppDeleting
    from .app_deleting_state import AppDeletingState
    from .app_health import AppHealth
    from .app_list import AppList
    from .app_session import AppSession
    from .app_session_list import AppSessionList
    from .app_state import AppState
    from .app_visits import AppVisits
    from .app_visits_days_item import AppVisitsDaysItem
    from .app_visits_time_zone import AppVisitsTimeZone
    from .app_visits_totals import AppVisitsTotals
    from .card import Card
    from .component import Component
    from .component_kind import ComponentKind
    from .component_status import ComponentStatus
    from .delivery_result import DeliveryResult
    from .delivery_result_result import DeliveryResultResult
    from .deploy import Deploy
    from .deploy_client import DeployClient
    from .deploy_error import DeployError
    from .deploy_kind import DeployKind
    from .deploy_list import DeployList
    from .deploy_status import DeployStatus
    from .deploy_summary import DeploySummary
    from .deploy_summary_kind import DeploySummaryKind
    from .error import Error
    from .error_error import ErrorError
    from .error_error_code import ErrorErrorCode
    from .error_error_details import ErrorErrorDetails
    from .gallery_card import GalleryCard
    from .gallery_page import GalleryPage
    from .gallery_page_order import GalleryPageOrder
    from .gallery_ranking import GalleryRanking
    from .gallery_ranking_algorithm import GalleryRankingAlgorithm
    from .gate_session import GateSession
    from .listing import Listing
    from .listing_actions_item import ListingActionsItem
    from .listing_item import ListingItem
    from .listing_state import ListingState
    from .log_end import LogEnd
    from .log_end_error import LogEndError
    from .log_end_status import LogEndStatus
    from .log_line import LogLine
    from .log_line_src import LogLineSrc
    from .measure import Measure
    from .measure_ground import MeasureGround
    from .measure_result import MeasureResult
    from .open_app import OpenApp
    from .owner import Owner
    from .owner_kind import OwnerKind
    from .preview_settings import PreviewSettings
    from .preview_settings_visibility import PreviewSettingsVisibility
    from .release import Release
    from .release_detail import ReleaseDetail
    from .release_list import ReleaseList
    from .release_status import ReleaseStatus
    from .release_via import ReleaseVia
    from .report_item import ReportItem
    from .report_item_state import ReportItemState
    from .repository import Repository
    from .session_ref import SessionRef
    from .settings import Settings
    from .settings_update import SettingsUpdate
    from .thumbnail import Thumbnail
    from .visibility import Visibility
    from .visit_counts import VisitCounts
_dynamic_imports: typing.Dict[str, str] = {
    "AdminApp": ".admin_app",
    "AdminOwner": ".admin_owner",
    "AdminOwnerKind": ".admin_owner_kind",
    "App": ".app",
    "AppActionsItem": ".app_actions_item",
    "AppCluster": ".app_cluster",
    "AppDeleting": ".app_deleting",
    "AppDeletingState": ".app_deleting_state",
    "AppHealth": ".app_health",
    "AppList": ".app_list",
    "AppSession": ".app_session",
    "AppSessionList": ".app_session_list",
    "AppState": ".app_state",
    "AppVisits": ".app_visits",
    "AppVisitsDaysItem": ".app_visits_days_item",
    "AppVisitsTimeZone": ".app_visits_time_zone",
    "AppVisitsTotals": ".app_visits_totals",
    "Card": ".card",
    "Component": ".component",
    "ComponentKind": ".component_kind",
    "ComponentStatus": ".component_status",
    "DeliveryResult": ".delivery_result",
    "DeliveryResultResult": ".delivery_result_result",
    "Deploy": ".deploy",
    "DeployClient": ".deploy_client",
    "DeployError": ".deploy_error",
    "DeployKind": ".deploy_kind",
    "DeployList": ".deploy_list",
    "DeployStatus": ".deploy_status",
    "DeploySummary": ".deploy_summary",
    "DeploySummaryKind": ".deploy_summary_kind",
    "Error": ".error",
    "ErrorError": ".error_error",
    "ErrorErrorCode": ".error_error_code",
    "ErrorErrorDetails": ".error_error_details",
    "GalleryCard": ".gallery_card",
    "GalleryPage": ".gallery_page",
    "GalleryPageOrder": ".gallery_page_order",
    "GalleryRanking": ".gallery_ranking",
    "GalleryRankingAlgorithm": ".gallery_ranking_algorithm",
    "GateSession": ".gate_session",
    "Listing": ".listing",
    "ListingActionsItem": ".listing_actions_item",
    "ListingItem": ".listing_item",
    "ListingState": ".listing_state",
    "LogEnd": ".log_end",
    "LogEndError": ".log_end_error",
    "LogEndStatus": ".log_end_status",
    "LogLine": ".log_line",
    "LogLineSrc": ".log_line_src",
    "Measure": ".measure",
    "MeasureGround": ".measure_ground",
    "MeasureResult": ".measure_result",
    "OpenApp": ".open_app",
    "Owner": ".owner",
    "OwnerKind": ".owner_kind",
    "PreviewSettings": ".preview_settings",
    "PreviewSettingsVisibility": ".preview_settings_visibility",
    "Release": ".release",
    "ReleaseDetail": ".release_detail",
    "ReleaseList": ".release_list",
    "ReleaseStatus": ".release_status",
    "ReleaseVia": ".release_via",
    "ReportItem": ".report_item",
    "ReportItemState": ".report_item_state",
    "Repository": ".repository",
    "SessionRef": ".session_ref",
    "Settings": ".settings",
    "SettingsUpdate": ".settings_update",
    "Thumbnail": ".thumbnail",
    "Visibility": ".visibility",
    "VisitCounts": ".visit_counts",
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
    "AdminApp",
    "AdminOwner",
    "AdminOwnerKind",
    "App",
    "AppActionsItem",
    "AppCluster",
    "AppDeleting",
    "AppDeletingState",
    "AppHealth",
    "AppList",
    "AppSession",
    "AppSessionList",
    "AppState",
    "AppVisits",
    "AppVisitsDaysItem",
    "AppVisitsTimeZone",
    "AppVisitsTotals",
    "Card",
    "Component",
    "ComponentKind",
    "ComponentStatus",
    "DeliveryResult",
    "DeliveryResultResult",
    "Deploy",
    "DeployClient",
    "DeployError",
    "DeployKind",
    "DeployList",
    "DeployStatus",
    "DeploySummary",
    "DeploySummaryKind",
    "Error",
    "ErrorError",
    "ErrorErrorCode",
    "ErrorErrorDetails",
    "GalleryCard",
    "GalleryPage",
    "GalleryPageOrder",
    "GalleryRanking",
    "GalleryRankingAlgorithm",
    "GateSession",
    "Listing",
    "ListingActionsItem",
    "ListingItem",
    "ListingState",
    "LogEnd",
    "LogEndError",
    "LogEndStatus",
    "LogLine",
    "LogLineSrc",
    "Measure",
    "MeasureGround",
    "MeasureResult",
    "OpenApp",
    "Owner",
    "OwnerKind",
    "PreviewSettings",
    "PreviewSettingsVisibility",
    "Release",
    "ReleaseDetail",
    "ReleaseList",
    "ReleaseStatus",
    "ReleaseVia",
    "ReportItem",
    "ReportItemState",
    "Repository",
    "SessionRef",
    "Settings",
    "SettingsUpdate",
    "Thumbnail",
    "Visibility",
    "VisitCounts",
]
