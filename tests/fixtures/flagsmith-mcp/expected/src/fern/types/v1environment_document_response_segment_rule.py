

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .v1environment_document_response_segment_condition import V1EnvironmentDocumentResponseSegmentCondition
from .v1environment_document_response_segment_rule_type_enum import V1EnvironmentDocumentResponseSegmentRuleTypeEnum


class V1EnvironmentDocumentResponseSegmentRule(UniversalBaseModel):
    """
    Represents a rule within a segment used by Flagsmith engine. Root rules usually contain nested rules.
    """

    type: V1EnvironmentDocumentResponseSegmentRuleTypeEnum
    rules: typing.List["V1EnvironmentDocumentResponseSegmentRule"]
    conditions: typing.List[V1EnvironmentDocumentResponseSegmentCondition]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(V1EnvironmentDocumentResponseSegmentRule)
