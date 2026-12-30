

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .evidence_export_result_policy_versions_value_state_state import EvidenceExportResultPolicyVersionsValueStateState


class EvidenceExportResultPolicyVersionsValueState(UniversalBaseModel):
    state: EvidenceExportResultPolicyVersionsValueStateState

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
