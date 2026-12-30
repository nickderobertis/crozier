

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .status_result_decision_store import StatusResultDecisionStore
from .status_result_evidence_emission import StatusResultEvidenceEmission
from .status_result_integrity_grade import StatusResultIntegrityGrade
from .status_result_principal import StatusResultPrincipal
from .status_result_store import StatusResultStore


class StatusResult(UniversalBaseModel):
    """
    The caller-visible state and supported contract generations.
    """

    contract_generation: int
    decision_store: typing.Optional[StatusResultDecisionStore] = pydantic.Field(default=None)
    """
    The decision authority this daemon composed and what its last reconciliation of each scope found; counts and cursors are null, never zero, when it has not run (article 2).
    """

    evidence_emission: typing.Optional[StatusResultEvidenceEmission] = pydantic.Field(default=None)
    """
    Whether the evidence pipeline is delivering to its store, and what it is holding when it is not. Article 10 makes the pipeline declare its gaps; a store refusing appends holds them where no reader of the chain can see them.
    """

    integrity_grade: StatusResultIntegrityGrade
    principal: StatusResultPrincipal = pydantic.Field()
    """
    The principal as the peer credential established it.
    """

    privacy_provider: str
    store: StatusResultStore
    supported_generations: typing.List[int]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
