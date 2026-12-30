

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .execution_evidence_state import ExecutionEvidenceState
from .stream_consistency import StreamConsistency


class ExecutionEvidence(UniversalBaseModel):
    """
    How the evaluated model consumed the signal (plan S18). Present for streaming variants only; offline
    results are segment-wise from a zero state and say so through ``ModelEvidence.execution_semantics``.
    """

    chunk_samples: int
    consistency: StreamConsistency
    history_samples: typing.Optional[int] = None
    lookahead_s: typing.Optional[float] = None
    lookahead_samples: int
    semantics: str
    state: ExecutionEvidenceState
    warmup_samples: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
