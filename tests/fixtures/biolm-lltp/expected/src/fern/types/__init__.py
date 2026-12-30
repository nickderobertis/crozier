



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .artifact import Artifact
    from .assigned_to import AssignedTo
    from .biosecurity_attestation import BiosecurityAttestation
    from .biosecurity_block import BiosecurityBlock
    from .biosecurity_status import BiosecurityStatus
    from .boolean_parameter import BooleanParameter
    from .cancel_ack import CancelAck
    from .checksum import Checksum
    from .data_quality import DataQuality
    from .dataset import Dataset
    from .dataset_id import DatasetId
    from .entity import Entity
    from .enum_parameter import EnumParameter
    from .envelope_base import EnvelopeBase
    from .fulfillment_ack import FulfillmentAck
    from .fulfillment_envelope_message_type import FulfillmentEnvelopeMessageType
    from .lineage import Lineage
    from .lltp_version import LltpVersion
    from .message_id import MessageId
    from .message_type import MessageType
    from .metric import Metric
    from .number_parameter import NumberParameter
    from .order_envelope_message_type import OrderEnvelopeMessageType
    from .order_id import OrderId
    from .order_status import OrderStatus
    from .order_status_response import OrderStatusResponse
    from .order_summary import OrderSummary
    from .participant import Participant
    from .participant_role import ParticipantRole
    from .problem_details import ProblemDetails
    from .provider_id import ProviderId
    from .provider_manifest import ProviderManifest
    from .provider_policies import ProviderPolicies
    from .provider_webhooks import ProviderWebhooks
    from .relay_hint import RelayHint
    from .requirement_id import RequirementId
    from .requirement_instance import RequirementInstance
    from .requirement_status import RequirementStatus
    from .requirement_template import RequirementTemplate
    from .requirement_type import RequirementType
    from .result_envelope import ResultEnvelope
    from .result_envelope_message_type import ResultEnvelopeMessageType
    from .result_payload import ResultPayload
    from .sequence_result import SequenceResult
    from .sequence_result_parameters_value import SequenceResultParametersValue
    from .service_definition import ServiceDefinition
    from .service_id import ServiceId
    from .service_parameter import (
        ServiceParameter,
        ServiceParameter_Boolean,
        ServiceParameter_Enum,
        ServiceParameter_Number,
        ServiceParameter_String,
    )
    from .status_envelope import StatusEnvelope
    from .status_envelope_message_type import StatusEnvelopeMessageType
    from .string_parameter import StringParameter
    from .timestamp import Timestamp
    from .turnaround_days import TurnaroundDays
    from .uri import Uri
_dynamic_imports: typing.Dict[str, str] = {
    "Artifact": ".artifact",
    "AssignedTo": ".assigned_to",
    "BiosecurityAttestation": ".biosecurity_attestation",
    "BiosecurityBlock": ".biosecurity_block",
    "BiosecurityStatus": ".biosecurity_status",
    "BooleanParameter": ".boolean_parameter",
    "CancelAck": ".cancel_ack",
    "Checksum": ".checksum",
    "DataQuality": ".data_quality",
    "Dataset": ".dataset",
    "DatasetId": ".dataset_id",
    "Entity": ".entity",
    "EnumParameter": ".enum_parameter",
    "EnvelopeBase": ".envelope_base",
    "FulfillmentAck": ".fulfillment_ack",
    "FulfillmentEnvelopeMessageType": ".fulfillment_envelope_message_type",
    "Lineage": ".lineage",
    "LltpVersion": ".lltp_version",
    "MessageId": ".message_id",
    "MessageType": ".message_type",
    "Metric": ".metric",
    "NumberParameter": ".number_parameter",
    "OrderEnvelopeMessageType": ".order_envelope_message_type",
    "OrderId": ".order_id",
    "OrderStatus": ".order_status",
    "OrderStatusResponse": ".order_status_response",
    "OrderSummary": ".order_summary",
    "Participant": ".participant",
    "ParticipantRole": ".participant_role",
    "ProblemDetails": ".problem_details",
    "ProviderId": ".provider_id",
    "ProviderManifest": ".provider_manifest",
    "ProviderPolicies": ".provider_policies",
    "ProviderWebhooks": ".provider_webhooks",
    "RelayHint": ".relay_hint",
    "RequirementId": ".requirement_id",
    "RequirementInstance": ".requirement_instance",
    "RequirementStatus": ".requirement_status",
    "RequirementTemplate": ".requirement_template",
    "RequirementType": ".requirement_type",
    "ResultEnvelope": ".result_envelope",
    "ResultEnvelopeMessageType": ".result_envelope_message_type",
    "ResultPayload": ".result_payload",
    "SequenceResult": ".sequence_result",
    "SequenceResultParametersValue": ".sequence_result_parameters_value",
    "ServiceDefinition": ".service_definition",
    "ServiceId": ".service_id",
    "ServiceParameter": ".service_parameter",
    "ServiceParameter_Boolean": ".service_parameter",
    "ServiceParameter_Enum": ".service_parameter",
    "ServiceParameter_Number": ".service_parameter",
    "ServiceParameter_String": ".service_parameter",
    "StatusEnvelope": ".status_envelope",
    "StatusEnvelopeMessageType": ".status_envelope_message_type",
    "StringParameter": ".string_parameter",
    "Timestamp": ".timestamp",
    "TurnaroundDays": ".turnaround_days",
    "Uri": ".uri",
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
    "Artifact",
    "AssignedTo",
    "BiosecurityAttestation",
    "BiosecurityBlock",
    "BiosecurityStatus",
    "BooleanParameter",
    "CancelAck",
    "Checksum",
    "DataQuality",
    "Dataset",
    "DatasetId",
    "Entity",
    "EnumParameter",
    "EnvelopeBase",
    "FulfillmentAck",
    "FulfillmentEnvelopeMessageType",
    "Lineage",
    "LltpVersion",
    "MessageId",
    "MessageType",
    "Metric",
    "NumberParameter",
    "OrderEnvelopeMessageType",
    "OrderId",
    "OrderStatus",
    "OrderStatusResponse",
    "OrderSummary",
    "Participant",
    "ParticipantRole",
    "ProblemDetails",
    "ProviderId",
    "ProviderManifest",
    "ProviderPolicies",
    "ProviderWebhooks",
    "RelayHint",
    "RequirementId",
    "RequirementInstance",
    "RequirementStatus",
    "RequirementTemplate",
    "RequirementType",
    "ResultEnvelope",
    "ResultEnvelopeMessageType",
    "ResultPayload",
    "SequenceResult",
    "SequenceResultParametersValue",
    "ServiceDefinition",
    "ServiceId",
    "ServiceParameter",
    "ServiceParameter_Boolean",
    "ServiceParameter_Enum",
    "ServiceParameter_Number",
    "ServiceParameter_String",
    "StatusEnvelope",
    "StatusEnvelopeMessageType",
    "StringParameter",
    "Timestamp",
    "TurnaroundDays",
    "Uri",
]
