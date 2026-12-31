

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .metadata_evidence_status import MetadataEvidenceStatus
from .rule_disposition import RuleDisposition


class TrackerPolicyDecision(UniversalBaseModel):
    blocking: bool
    code: str
    decision: str
    disposition: typing.Optional[RuleDisposition] = None
    evidence_status: typing_extensions.Annotated[
        typing.Optional[MetadataEvidenceStatus],
        FieldMetadata(alias="evidenceStatus"),
        pydantic.Field(alias="evidenceStatus"),
    ] = None
    message: typing.Optional[str] = None
    naming_role: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="namingRole"), pydantic.Field(alias="namingRole")
    ] = None
    naming_rule_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="namingRuleId"), pydantic.Field(alias="namingRuleId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
