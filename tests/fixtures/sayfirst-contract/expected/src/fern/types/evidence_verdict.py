

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .evidence_verdict_condition import EvidenceVerdictCondition
from .evidence_verdict_declared_gaps_item import EvidenceVerdictDeclaredGapsItem
from .evidence_verdict_grades_item import EvidenceVerdictGradesItem


class EvidenceVerdict(UniversalBaseModel):
    """
    Verification of one range of one scope chain.
    """

    condition: EvidenceVerdictCondition
    covers_an_entry: bool
    declared_gaps: typing.List[EvidenceVerdictDeclaredGapsItem]
    expected: typing.Optional[str] = None
    found: typing.Optional[str] = None
    from_sequence: int
    grades: typing.List[EvidenceVerdictGradesItem]
    scope: str
    sequence: typing.Optional[int] = None
    to_sequence: typing.Optional[int] = None
    up_to: typing.Optional[int] = None
    version: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
