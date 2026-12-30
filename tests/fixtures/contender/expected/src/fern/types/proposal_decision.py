

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ingest_verdict import IngestVerdict


class ProposalDecision(UniversalBaseModel):
    """
    The Judge's advisory verdict carried on a proposal (PR-E E2) — server-built from the Judge's
    structured output, never client-set. Advisory only (invariant 6).
    """

    reason: typing.Optional[str] = None
    verdict: IngestVerdict

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
