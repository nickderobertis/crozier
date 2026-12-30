



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .accepted_thread import AcceptedThread
    from .admin_provider_status import AdminProviderStatus
    from .admin_status import AdminStatus
    from .agent_done import AgentDone
    from .agent_done_type import AgentDoneType
    from .agent_failure import AgentFailure
    from .agent_progress import AgentProgress
    from .agent_progress_type import AgentProgressType
    from .agent_report import AgentReport
    from .agent_report_type import AgentReportType
    from .agent_started import AgentStarted
    from .agent_started_type import AgentStartedType
    from .anchor_kind import AnchorKind
    from .application import Application
    from .application_conflict import ApplicationConflict
    from .application_summary import ApplicationSummary
    from .apply_conflict import ApplyConflict
    from .apply_feedback_request import ApplyFeedbackRequest
    from .apply_result import ApplyResult
    from .auth_user import AuthUser
    from .auth_user_role import AuthUserRole
    from .basics import Basics
    from .bulk_decide_item import BulkDecideItem
    from .certificate import Certificate
    from .conflict_code import ConflictCode
    from .conflict_error_body import ConflictErrorBody
    from .created_cv import CreatedCv
    from .cv_summary import CvSummary
    from .decision import Decision
    from .editor_report import EditorReport
    from .education_entry import EducationEntry
    from .evidence import Evidence
    from .export_blocked import ExportBlocked
    from .extracted_certificate import ExtractedCertificate
    from .extracted_education import ExtractedEducation
    from .extracted_language import ExtractedLanguage
    from .extracted_profile_link import ExtractedProfileLink
    from .extracted_skill import ExtractedSkill
    from .extracted_work import ExtractedWork
    from .fact_check_report import FactCheckReport
    from .fact_check_thread import FactCheckThread
    from .fact_verdict import FactVerdict
    from .gatekeeper_verdict import GatekeeperVerdict
    from .health import Health
    from .highlight import Highlight
    from .http_validation_error import HttpValidationError
    from .ingest_relationship import IngestRelationship
    from .ingest_run_status import IngestRunStatus
    from .ingest_source_type import IngestSourceType
    from .ingest_unit_kind import IngestUnitKind
    from .ingest_verdict import IngestVerdict
    from .ingestion_proposal import IngestionProposal
    from .ingestion_run import IngestionRun
    from .ingestion_run_bundle import IngestionRunBundle
    from .job_spec import JobSpec
    from .language import Language
    from .location import Location
    from .master_profile import MasterProfile
    from .membership import Membership
    from .ok_response import OkResponse
    from .origin import Origin
    from .profile_link import ProfileLink
    from .proposal_action import ProposalAction
    from .proposal_content import ProposalContent
    from .proposal_decision import ProposalDecision
    from .proposal_status import ProposalStatus
    from .proposed_field import ProposedField
    from .proposed_highlight import ProposedHighlight
    from .provider import Provider
    from .provider_key_status import ProviderKeyStatus
    from .provider_model_status import ProviderModelStatus
    from .render_bundle import RenderBundle
    from .review_bundle import ReviewBundle
    from .review_request import ReviewRequest
    from .run_done import RunDone
    from .run_done_type import RunDoneType
    from .saved_review import SavedReview
    from .schema_bundle import SchemaBundle
    from .section_type import SectionType
    from .seniority import Seniority
    from .severity import Severity
    from .skill import Skill
    from .slop_flag import SlopFlag
    from .slop_report import SlopReport
    from .slop_thread import SlopThread
    from .stage_event import StageEvent
    from .sync_models_response import SyncModelsResponse
    from .tailored_bullet import TailoredBullet
    from .tailored_cv import TailoredCv
    from .tailored_item import TailoredItem
    from .tailored_section import TailoredSection
    from .thread import Thread
    from .thread_decision import ThreadDecision
    from .tone import Tone
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
    from .work_entry import WorkEntry
    from .workspace import Workspace
_dynamic_imports: typing.Dict[str, str] = {
    "AcceptedThread": ".accepted_thread",
    "AdminProviderStatus": ".admin_provider_status",
    "AdminStatus": ".admin_status",
    "AgentDone": ".agent_done",
    "AgentDoneType": ".agent_done_type",
    "AgentFailure": ".agent_failure",
    "AgentProgress": ".agent_progress",
    "AgentProgressType": ".agent_progress_type",
    "AgentReport": ".agent_report",
    "AgentReportType": ".agent_report_type",
    "AgentStarted": ".agent_started",
    "AgentStartedType": ".agent_started_type",
    "AnchorKind": ".anchor_kind",
    "Application": ".application",
    "ApplicationConflict": ".application_conflict",
    "ApplicationSummary": ".application_summary",
    "ApplyConflict": ".apply_conflict",
    "ApplyFeedbackRequest": ".apply_feedback_request",
    "ApplyResult": ".apply_result",
    "AuthUser": ".auth_user",
    "AuthUserRole": ".auth_user_role",
    "Basics": ".basics",
    "BulkDecideItem": ".bulk_decide_item",
    "Certificate": ".certificate",
    "ConflictCode": ".conflict_code",
    "ConflictErrorBody": ".conflict_error_body",
    "CreatedCv": ".created_cv",
    "CvSummary": ".cv_summary",
    "Decision": ".decision",
    "EditorReport": ".editor_report",
    "EducationEntry": ".education_entry",
    "Evidence": ".evidence",
    "ExportBlocked": ".export_blocked",
    "ExtractedCertificate": ".extracted_certificate",
    "ExtractedEducation": ".extracted_education",
    "ExtractedLanguage": ".extracted_language",
    "ExtractedProfileLink": ".extracted_profile_link",
    "ExtractedSkill": ".extracted_skill",
    "ExtractedWork": ".extracted_work",
    "FactCheckReport": ".fact_check_report",
    "FactCheckThread": ".fact_check_thread",
    "FactVerdict": ".fact_verdict",
    "GatekeeperVerdict": ".gatekeeper_verdict",
    "Health": ".health",
    "Highlight": ".highlight",
    "HttpValidationError": ".http_validation_error",
    "IngestRelationship": ".ingest_relationship",
    "IngestRunStatus": ".ingest_run_status",
    "IngestSourceType": ".ingest_source_type",
    "IngestUnitKind": ".ingest_unit_kind",
    "IngestVerdict": ".ingest_verdict",
    "IngestionProposal": ".ingestion_proposal",
    "IngestionRun": ".ingestion_run",
    "IngestionRunBundle": ".ingestion_run_bundle",
    "JobSpec": ".job_spec",
    "Language": ".language",
    "Location": ".location",
    "MasterProfile": ".master_profile",
    "Membership": ".membership",
    "OkResponse": ".ok_response",
    "Origin": ".origin",
    "ProfileLink": ".profile_link",
    "ProposalAction": ".proposal_action",
    "ProposalContent": ".proposal_content",
    "ProposalDecision": ".proposal_decision",
    "ProposalStatus": ".proposal_status",
    "ProposedField": ".proposed_field",
    "ProposedHighlight": ".proposed_highlight",
    "Provider": ".provider",
    "ProviderKeyStatus": ".provider_key_status",
    "ProviderModelStatus": ".provider_model_status",
    "RenderBundle": ".render_bundle",
    "ReviewBundle": ".review_bundle",
    "ReviewRequest": ".review_request",
    "RunDone": ".run_done",
    "RunDoneType": ".run_done_type",
    "SavedReview": ".saved_review",
    "SchemaBundle": ".schema_bundle",
    "SectionType": ".section_type",
    "Seniority": ".seniority",
    "Severity": ".severity",
    "Skill": ".skill",
    "SlopFlag": ".slop_flag",
    "SlopReport": ".slop_report",
    "SlopThread": ".slop_thread",
    "StageEvent": ".stage_event",
    "SyncModelsResponse": ".sync_models_response",
    "TailoredBullet": ".tailored_bullet",
    "TailoredCv": ".tailored_cv",
    "TailoredItem": ".tailored_item",
    "TailoredSection": ".tailored_section",
    "Thread": ".thread",
    "ThreadDecision": ".thread_decision",
    "Tone": ".tone",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
    "WorkEntry": ".work_entry",
    "Workspace": ".workspace",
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
    "AcceptedThread",
    "AdminProviderStatus",
    "AdminStatus",
    "AgentDone",
    "AgentDoneType",
    "AgentFailure",
    "AgentProgress",
    "AgentProgressType",
    "AgentReport",
    "AgentReportType",
    "AgentStarted",
    "AgentStartedType",
    "AnchorKind",
    "Application",
    "ApplicationConflict",
    "ApplicationSummary",
    "ApplyConflict",
    "ApplyFeedbackRequest",
    "ApplyResult",
    "AuthUser",
    "AuthUserRole",
    "Basics",
    "BulkDecideItem",
    "Certificate",
    "ConflictCode",
    "ConflictErrorBody",
    "CreatedCv",
    "CvSummary",
    "Decision",
    "EditorReport",
    "EducationEntry",
    "Evidence",
    "ExportBlocked",
    "ExtractedCertificate",
    "ExtractedEducation",
    "ExtractedLanguage",
    "ExtractedProfileLink",
    "ExtractedSkill",
    "ExtractedWork",
    "FactCheckReport",
    "FactCheckThread",
    "FactVerdict",
    "GatekeeperVerdict",
    "Health",
    "Highlight",
    "HttpValidationError",
    "IngestRelationship",
    "IngestRunStatus",
    "IngestSourceType",
    "IngestUnitKind",
    "IngestVerdict",
    "IngestionProposal",
    "IngestionRun",
    "IngestionRunBundle",
    "JobSpec",
    "Language",
    "Location",
    "MasterProfile",
    "Membership",
    "OkResponse",
    "Origin",
    "ProfileLink",
    "ProposalAction",
    "ProposalContent",
    "ProposalDecision",
    "ProposalStatus",
    "ProposedField",
    "ProposedHighlight",
    "Provider",
    "ProviderKeyStatus",
    "ProviderModelStatus",
    "RenderBundle",
    "ReviewBundle",
    "ReviewRequest",
    "RunDone",
    "RunDoneType",
    "SavedReview",
    "SchemaBundle",
    "SectionType",
    "Seniority",
    "Severity",
    "Skill",
    "SlopFlag",
    "SlopReport",
    "SlopThread",
    "StageEvent",
    "SyncModelsResponse",
    "TailoredBullet",
    "TailoredCv",
    "TailoredItem",
    "TailoredSection",
    "Thread",
    "ThreadDecision",
    "Tone",
    "ValidationError",
    "ValidationErrorLocItem",
    "WorkEntry",
    "Workspace",
]
