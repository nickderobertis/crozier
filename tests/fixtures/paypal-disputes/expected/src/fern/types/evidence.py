

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .action_info import ActionInfo
from .date_time import DateTime
from .definitions_document_list import DefinitionsDocumentList
from .dispute_lifecycle_stage import DisputeLifecycleStage
from .evidence_evidence_type import EvidenceEvidenceType
from .evidence_info import EvidenceInfo
from .evidence_source import EvidenceSource
from .item_type import ItemType


class Evidence(UniversalBaseModel):
    """
    A merchant- or customer-submitted evidence document. evidence_info is expected for PROOF_OF_FULFILLMENT,PROOF_OF_REFUND and PROOF_OF_RETURN evidence types. documents and notes can be given for rest of the evidence types.
    """

    evidence_type: typing.Optional[EvidenceEvidenceType] = pydantic.Field(default=None)
    """
    The evidence type.
    """

    evidence_info: typing.Optional[EvidenceInfo] = None
    documents: typing.Optional[DefinitionsDocumentList] = None
    notes: typing.Optional[str] = pydantic.Field(default=None)
    """
    Any evidence-related notes.
    """

    source: typing.Optional[EvidenceSource] = pydantic.Field(default=None)
    """
    The source of the evidence.
    """

    date: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the evidence was received, in [Internet date and time format](http://tools.ietf.org/html/rfc3339#section-5.6).
    """

    item_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The item ID. If the merchant provides multiple pieces of evidence and the transaction has multiple item IDs, the merchant can use this value to associate a piece of evidence with an item ID.
    """

    item_type: typing.Optional[ItemType] = pydantic.Field(default=None)
    """
    The item type for which the evidence is requested or submitted.
    """

    action_info: typing.Optional[ActionInfo] = pydantic.Field(default=None)
    """
    The action details for the information. Includes additional information such as the action for which the evidence was requested/submitted, and whether the evidence is mandatory for the corresponding action.
    """

    dispute_life_cycle_stage: typing.Optional[DisputeLifecycleStage] = pydantic.Field(default=None)
    """
    The dispute life cycle stage for the evidence.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
