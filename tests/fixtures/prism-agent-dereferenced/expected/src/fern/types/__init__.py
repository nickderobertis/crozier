



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .action_type import ActionType
    from .arr import Arr
    from .bool_ import Bool
    from .connection import Connection
    from .connection_invitation import ConnectionInvitation
    from .connection_role import ConnectionRole
    from .connection_state import ConnectionState
    from .connections_page import ConnectionsPage
    from .create_managed_did_request_document_template import CreateManagedDidRequestDocumentTemplate
    from .create_managed_did_response import CreateManagedDidResponse
    from .credential_schema_input import CredentialSchemaInput
    from .credential_schema_response import CredentialSchemaResponse
    from .credential_schema_response_page import CredentialSchemaResponsePage
    from .did_document import DidDocument
    from .did_document_metadata import DidDocumentMetadata
    from .did_operation_response import DidOperationResponse
    from .did_operation_submission import DidOperationSubmission
    from .did_resolution_metadata import DidResolutionMetadata
    from .did_resolution_result import DidResolutionResult
    from .error_response import ErrorResponse
    from .health_info import HealthInfo
    from .issue_credential_record import IssueCredentialRecord
    from .issue_credential_record_page import IssueCredentialRecordPage
    from .json import Json
    from .managed_did import ManagedDid
    from .managed_did_key_template import ManagedDidKeyTemplate
    from .managed_did_page import ManagedDidPage
    from .null import Null
    from .num import Num
    from .obj import Obj
    from .options import Options
    from .patch_context_action import PatchContextAction
    from .presentation_status import PresentationStatus
    from .presentation_status_page import PresentationStatusPage
    from .presentation_status_status import PresentationStatusStatus
    from .proof import Proof
    from .proof_request_aux import ProofRequestAux
    from .public_key_jwk import PublicKeyJwk
    from .purpose import Purpose
    from .remove_entry_by_id import RemoveEntryById
    from .request_presentation_output import RequestPresentationOutput
    from .service import Service
    from .service_type import ServiceType
    from .str import Str
    from .update_managed_did_request_action import UpdateManagedDidRequestAction
    from .update_managed_did_service_action import UpdateManagedDidServiceAction
    from .update_managed_did_service_action_type import UpdateManagedDidServiceActionType
    from .verification_method import VerificationMethod
    from .verification_policy import VerificationPolicy
    from .verification_policy_constraint import VerificationPolicyConstraint
    from .verification_policy_input import VerificationPolicyInput
    from .verification_policy_page import VerificationPolicyPage
_dynamic_imports: typing.Dict[str, str] = {
    "ActionType": ".action_type",
    "Arr": ".arr",
    "Bool": ".bool_",
    "Connection": ".connection",
    "ConnectionInvitation": ".connection_invitation",
    "ConnectionRole": ".connection_role",
    "ConnectionState": ".connection_state",
    "ConnectionsPage": ".connections_page",
    "CreateManagedDidRequestDocumentTemplate": ".create_managed_did_request_document_template",
    "CreateManagedDidResponse": ".create_managed_did_response",
    "CredentialSchemaInput": ".credential_schema_input",
    "CredentialSchemaResponse": ".credential_schema_response",
    "CredentialSchemaResponsePage": ".credential_schema_response_page",
    "DidDocument": ".did_document",
    "DidDocumentMetadata": ".did_document_metadata",
    "DidOperationResponse": ".did_operation_response",
    "DidOperationSubmission": ".did_operation_submission",
    "DidResolutionMetadata": ".did_resolution_metadata",
    "DidResolutionResult": ".did_resolution_result",
    "ErrorResponse": ".error_response",
    "HealthInfo": ".health_info",
    "IssueCredentialRecord": ".issue_credential_record",
    "IssueCredentialRecordPage": ".issue_credential_record_page",
    "Json": ".json",
    "ManagedDid": ".managed_did",
    "ManagedDidKeyTemplate": ".managed_did_key_template",
    "ManagedDidPage": ".managed_did_page",
    "Null": ".null",
    "Num": ".num",
    "Obj": ".obj",
    "Options": ".options",
    "PatchContextAction": ".patch_context_action",
    "PresentationStatus": ".presentation_status",
    "PresentationStatusPage": ".presentation_status_page",
    "PresentationStatusStatus": ".presentation_status_status",
    "Proof": ".proof",
    "ProofRequestAux": ".proof_request_aux",
    "PublicKeyJwk": ".public_key_jwk",
    "Purpose": ".purpose",
    "RemoveEntryById": ".remove_entry_by_id",
    "RequestPresentationOutput": ".request_presentation_output",
    "Service": ".service",
    "ServiceType": ".service_type",
    "Str": ".str",
    "UpdateManagedDidRequestAction": ".update_managed_did_request_action",
    "UpdateManagedDidServiceAction": ".update_managed_did_service_action",
    "UpdateManagedDidServiceActionType": ".update_managed_did_service_action_type",
    "VerificationMethod": ".verification_method",
    "VerificationPolicy": ".verification_policy",
    "VerificationPolicyConstraint": ".verification_policy_constraint",
    "VerificationPolicyInput": ".verification_policy_input",
    "VerificationPolicyPage": ".verification_policy_page",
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
    "ActionType",
    "Arr",
    "Bool",
    "Connection",
    "ConnectionInvitation",
    "ConnectionRole",
    "ConnectionState",
    "ConnectionsPage",
    "CreateManagedDidRequestDocumentTemplate",
    "CreateManagedDidResponse",
    "CredentialSchemaInput",
    "CredentialSchemaResponse",
    "CredentialSchemaResponsePage",
    "DidDocument",
    "DidDocumentMetadata",
    "DidOperationResponse",
    "DidOperationSubmission",
    "DidResolutionMetadata",
    "DidResolutionResult",
    "ErrorResponse",
    "HealthInfo",
    "IssueCredentialRecord",
    "IssueCredentialRecordPage",
    "Json",
    "ManagedDid",
    "ManagedDidKeyTemplate",
    "ManagedDidPage",
    "Null",
    "Num",
    "Obj",
    "Options",
    "PatchContextAction",
    "PresentationStatus",
    "PresentationStatusPage",
    "PresentationStatusStatus",
    "Proof",
    "ProofRequestAux",
    "PublicKeyJwk",
    "Purpose",
    "RemoveEntryById",
    "RequestPresentationOutput",
    "Service",
    "ServiceType",
    "Str",
    "UpdateManagedDidRequestAction",
    "UpdateManagedDidServiceAction",
    "UpdateManagedDidServiceActionType",
    "VerificationMethod",
    "VerificationPolicy",
    "VerificationPolicyConstraint",
    "VerificationPolicyInput",
    "VerificationPolicyPage",
]
