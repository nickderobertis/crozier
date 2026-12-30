

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .evidence_type import EvidenceType


class EvaluationConfig(UniversalBaseModel):
    checkpoint_selection_metric: typing.Optional[str] = None
    chunk_samples: typing.Optional[int] = None
    evidence_type: typing.Optional[EvidenceType] = None
    profile_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
