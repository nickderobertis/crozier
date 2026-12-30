

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .evidence_verdict_declared_gaps_item_reason import EvidenceVerdictDeclaredGapsItemReason


class EvidenceVerdictDeclaredGapsItem(UniversalBaseModel):
    count: int
    reason: EvidenceVerdictDeclaredGapsItemReason
    sequence: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
