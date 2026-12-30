



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .approval_resolve_request_resolution import ApprovalResolveRequestResolution
    from .approval_result import ApprovalResult
    from .approval_result_authority import ApprovalResultAuthority
    from .approval_result_state import ApprovalResultState
    from .decision_record import DecisionRecord
    from .decision_record_authority import DecisionRecordAuthority
    from .decision_record_correlation_source import DecisionRecordCorrelationSource
    from .decision_record_outcome import DecisionRecordOutcome
    from .decision_record_principal import DecisionRecordPrincipal
    from .decision_record_reason import DecisionRecordReason
    from .decision_result import DecisionResult
    from .decision_result_authority import DecisionResultAuthority
    from .decision_result_correlation_source import DecisionResultCorrelationSource
    from .decision_result_outcome import DecisionResultOutcome
    from .decision_result_principal import DecisionResultPrincipal
    from .decision_result_reason import DecisionResultReason
    from .delegation import Delegation
    from .delegation_chain_item import DelegationChainItem
    from .evidence_entry import EvidenceEntry
    from .evidence_entry_kind import EvidenceEntryKind
    from .evidence_entry_writer import EvidenceEntryWriter
    from .evidence_entry_writer_kind import EvidenceEntryWriterKind
    from .evidence_export_result import EvidenceExportResult
    from .evidence_export_result_contract_version import EvidenceExportResultContractVersion
    from .evidence_export_result_policy_versions_value import EvidenceExportResultPolicyVersionsValue
    from .evidence_export_result_policy_versions_value_content import EvidenceExportResultPolicyVersionsValueContent
    from .evidence_export_result_policy_versions_value_content_state import (
        EvidenceExportResultPolicyVersionsValueContentState,
    )
    from .evidence_export_result_policy_versions_value_one import EvidenceExportResultPolicyVersionsValueOne
    from .evidence_export_result_policy_versions_value_one_state import EvidenceExportResultPolicyVersionsValueOneState
    from .evidence_export_result_policy_versions_value_state import EvidenceExportResultPolicyVersionsValueState
    from .evidence_export_result_policy_versions_value_state_state import (
        EvidenceExportResultPolicyVersionsValueStateState,
    )
    from .evidence_page_result import EvidencePageResult
    from .evidence_page_result_contract_version import EvidencePageResultContractVersion
    from .evidence_verdict import EvidenceVerdict
    from .evidence_verdict_condition import EvidenceVerdictCondition
    from .evidence_verdict_declared_gaps_item import EvidenceVerdictDeclaredGapsItem
    from .evidence_verdict_declared_gaps_item_reason import EvidenceVerdictDeclaredGapsItemReason
    from .evidence_verdict_grades_item import EvidenceVerdictGradesItem
    from .evidence_verdict_grades_item_grade import EvidenceVerdictGradesItemGrade
    from .grant import Grant
    from .grant_conditions import GrantConditions
    from .grant_signal import GrantSignal
    from .grant_signal_kind import GrantSignalKind
    from .grant_signal_reason import GrantSignalReason
    from .peer import Peer
    from .policy_status import PolicyStatus
    from .policy_status_authority import PolicyStatusAuthority
    from .policy_status_projection import PolicyStatusProjection
    from .policy_status_projection_in_step import PolicyStatusProjectionInStep
    from .principal import Principal
    from .principal_groups_status import PrincipalGroupsStatus
    from .problem_document import ProblemDocument
    from .status_result import StatusResult
    from .status_result_decision_store import StatusResultDecisionStore
    from .status_result_decision_store_reconciliations_item import StatusResultDecisionStoreReconciliationsItem
    from .status_result_decision_store_reconciliations_item_baseline import (
        StatusResultDecisionStoreReconciliationsItemBaseline,
    )
    from .status_result_decision_store_reconciliations_item_baseline_state import (
        StatusResultDecisionStoreReconciliationsItemBaselineState,
    )
    from .status_result_decision_store_reconciliations_item_state import (
        StatusResultDecisionStoreReconciliationsItemState,
    )
    from .status_result_decision_store_store import StatusResultDecisionStoreStore
    from .status_result_evidence_emission import StatusResultEvidenceEmission
    from .status_result_integrity_grade import StatusResultIntegrityGrade
    from .status_result_integrity_grade_basis import StatusResultIntegrityGradeBasis
    from .status_result_integrity_grade_grade import StatusResultIntegrityGradeGrade
    from .status_result_principal import StatusResultPrincipal
    from .status_result_store import StatusResultStore
    from .status_result_store_authority import StatusResultStoreAuthority
    from .whoami_result import WhoamiResult
    from .whoami_result_mode import WhoamiResultMode
    from .whoami_result_status import WhoamiResultStatus
_dynamic_imports: typing.Dict[str, str] = {
    "ApprovalResolveRequestResolution": ".approval_resolve_request_resolution",
    "ApprovalResult": ".approval_result",
    "ApprovalResultAuthority": ".approval_result_authority",
    "ApprovalResultState": ".approval_result_state",
    "DecisionRecord": ".decision_record",
    "DecisionRecordAuthority": ".decision_record_authority",
    "DecisionRecordCorrelationSource": ".decision_record_correlation_source",
    "DecisionRecordOutcome": ".decision_record_outcome",
    "DecisionRecordPrincipal": ".decision_record_principal",
    "DecisionRecordReason": ".decision_record_reason",
    "DecisionResult": ".decision_result",
    "DecisionResultAuthority": ".decision_result_authority",
    "DecisionResultCorrelationSource": ".decision_result_correlation_source",
    "DecisionResultOutcome": ".decision_result_outcome",
    "DecisionResultPrincipal": ".decision_result_principal",
    "DecisionResultReason": ".decision_result_reason",
    "Delegation": ".delegation",
    "DelegationChainItem": ".delegation_chain_item",
    "EvidenceEntry": ".evidence_entry",
    "EvidenceEntryKind": ".evidence_entry_kind",
    "EvidenceEntryWriter": ".evidence_entry_writer",
    "EvidenceEntryWriterKind": ".evidence_entry_writer_kind",
    "EvidenceExportResult": ".evidence_export_result",
    "EvidenceExportResultContractVersion": ".evidence_export_result_contract_version",
    "EvidenceExportResultPolicyVersionsValue": ".evidence_export_result_policy_versions_value",
    "EvidenceExportResultPolicyVersionsValueContent": ".evidence_export_result_policy_versions_value_content",
    "EvidenceExportResultPolicyVersionsValueContentState": ".evidence_export_result_policy_versions_value_content_state",
    "EvidenceExportResultPolicyVersionsValueOne": ".evidence_export_result_policy_versions_value_one",
    "EvidenceExportResultPolicyVersionsValueOneState": ".evidence_export_result_policy_versions_value_one_state",
    "EvidenceExportResultPolicyVersionsValueState": ".evidence_export_result_policy_versions_value_state",
    "EvidenceExportResultPolicyVersionsValueStateState": ".evidence_export_result_policy_versions_value_state_state",
    "EvidencePageResult": ".evidence_page_result",
    "EvidencePageResultContractVersion": ".evidence_page_result_contract_version",
    "EvidenceVerdict": ".evidence_verdict",
    "EvidenceVerdictCondition": ".evidence_verdict_condition",
    "EvidenceVerdictDeclaredGapsItem": ".evidence_verdict_declared_gaps_item",
    "EvidenceVerdictDeclaredGapsItemReason": ".evidence_verdict_declared_gaps_item_reason",
    "EvidenceVerdictGradesItem": ".evidence_verdict_grades_item",
    "EvidenceVerdictGradesItemGrade": ".evidence_verdict_grades_item_grade",
    "Grant": ".grant",
    "GrantConditions": ".grant_conditions",
    "GrantSignal": ".grant_signal",
    "GrantSignalKind": ".grant_signal_kind",
    "GrantSignalReason": ".grant_signal_reason",
    "Peer": ".peer",
    "PolicyStatus": ".policy_status",
    "PolicyStatusAuthority": ".policy_status_authority",
    "PolicyStatusProjection": ".policy_status_projection",
    "PolicyStatusProjectionInStep": ".policy_status_projection_in_step",
    "Principal": ".principal",
    "PrincipalGroupsStatus": ".principal_groups_status",
    "ProblemDocument": ".problem_document",
    "StatusResult": ".status_result",
    "StatusResultDecisionStore": ".status_result_decision_store",
    "StatusResultDecisionStoreReconciliationsItem": ".status_result_decision_store_reconciliations_item",
    "StatusResultDecisionStoreReconciliationsItemBaseline": ".status_result_decision_store_reconciliations_item_baseline",
    "StatusResultDecisionStoreReconciliationsItemBaselineState": ".status_result_decision_store_reconciliations_item_baseline_state",
    "StatusResultDecisionStoreReconciliationsItemState": ".status_result_decision_store_reconciliations_item_state",
    "StatusResultDecisionStoreStore": ".status_result_decision_store_store",
    "StatusResultEvidenceEmission": ".status_result_evidence_emission",
    "StatusResultIntegrityGrade": ".status_result_integrity_grade",
    "StatusResultIntegrityGradeBasis": ".status_result_integrity_grade_basis",
    "StatusResultIntegrityGradeGrade": ".status_result_integrity_grade_grade",
    "StatusResultPrincipal": ".status_result_principal",
    "StatusResultStore": ".status_result_store",
    "StatusResultStoreAuthority": ".status_result_store_authority",
    "WhoamiResult": ".whoami_result",
    "WhoamiResultMode": ".whoami_result_mode",
    "WhoamiResultStatus": ".whoami_result_status",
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
    "ApprovalResolveRequestResolution",
    "ApprovalResult",
    "ApprovalResultAuthority",
    "ApprovalResultState",
    "DecisionRecord",
    "DecisionRecordAuthority",
    "DecisionRecordCorrelationSource",
    "DecisionRecordOutcome",
    "DecisionRecordPrincipal",
    "DecisionRecordReason",
    "DecisionResult",
    "DecisionResultAuthority",
    "DecisionResultCorrelationSource",
    "DecisionResultOutcome",
    "DecisionResultPrincipal",
    "DecisionResultReason",
    "Delegation",
    "DelegationChainItem",
    "EvidenceEntry",
    "EvidenceEntryKind",
    "EvidenceEntryWriter",
    "EvidenceEntryWriterKind",
    "EvidenceExportResult",
    "EvidenceExportResultContractVersion",
    "EvidenceExportResultPolicyVersionsValue",
    "EvidenceExportResultPolicyVersionsValueContent",
    "EvidenceExportResultPolicyVersionsValueContentState",
    "EvidenceExportResultPolicyVersionsValueOne",
    "EvidenceExportResultPolicyVersionsValueOneState",
    "EvidenceExportResultPolicyVersionsValueState",
    "EvidenceExportResultPolicyVersionsValueStateState",
    "EvidencePageResult",
    "EvidencePageResultContractVersion",
    "EvidenceVerdict",
    "EvidenceVerdictCondition",
    "EvidenceVerdictDeclaredGapsItem",
    "EvidenceVerdictDeclaredGapsItemReason",
    "EvidenceVerdictGradesItem",
    "EvidenceVerdictGradesItemGrade",
    "Grant",
    "GrantConditions",
    "GrantSignal",
    "GrantSignalKind",
    "GrantSignalReason",
    "Peer",
    "PolicyStatus",
    "PolicyStatusAuthority",
    "PolicyStatusProjection",
    "PolicyStatusProjectionInStep",
    "Principal",
    "PrincipalGroupsStatus",
    "ProblemDocument",
    "StatusResult",
    "StatusResultDecisionStore",
    "StatusResultDecisionStoreReconciliationsItem",
    "StatusResultDecisionStoreReconciliationsItemBaseline",
    "StatusResultDecisionStoreReconciliationsItemBaselineState",
    "StatusResultDecisionStoreReconciliationsItemState",
    "StatusResultDecisionStoreStore",
    "StatusResultEvidenceEmission",
    "StatusResultIntegrityGrade",
    "StatusResultIntegrityGradeBasis",
    "StatusResultIntegrityGradeGrade",
    "StatusResultPrincipal",
    "StatusResultStore",
    "StatusResultStoreAuthority",
    "WhoamiResult",
    "WhoamiResultMode",
    "WhoamiResultStatus",
]
