

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .evidence_export_result_policy_versions_value_content_state import (
    EvidenceExportResultPolicyVersionsValueContentState,
)


class EvidenceExportResultPolicyVersionsValueContent(UniversalBaseModel):
    content: str = pydantic.Field()
    """
    The exact archived bytes, base64 without newlines; the whole administrator policy file, which discloses every rule and reason it holds to every reader admitted to export (A6).
    """

    state: EvidenceExportResultPolicyVersionsValueContentState

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
