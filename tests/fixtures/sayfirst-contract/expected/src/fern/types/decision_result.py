

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .decision_result_authority import DecisionResultAuthority
from .decision_result_correlation_source import DecisionResultCorrelationSource
from .decision_result_outcome import DecisionResultOutcome
from .decision_result_principal import DecisionResultPrincipal
from .decision_result_reason import DecisionResultReason


class DecisionResult(UniversalBaseModel):
    """
    An immutable authoritative decision.
    """

    approval_ref: typing.Optional[str] = None
    arguments_digest: typing.Optional[str] = None
    authority: DecisionResultAuthority
    capability: str
    contract_generation: int
    correlation: typing.Optional[str] = None
    correlation_source: typing.Optional[DecisionResultCorrelationSource] = pydantic.Field(default=None)
    """
    Who chose the bytes of correlation: the boundary that asked, or nobody. The daemon cannot prove a supplied value is an identifier; this marks its provenance.
    """

    decided_at: dt.datetime
    decision_ref: str
    evaluation_recipe: typing.Optional[str] = pydantic.Field(default=None)
    """
    The identifier of the evaluation recipe the decision was taken under; a reader that does not know it reports the record as unverifiable, never evaluates it under other semantics.
    """

    grant: typing.Optional[typing.Dict[str, typing.Any]] = None
    outcome: DecisionResultOutcome
    policy_version: typing.Optional[str] = None
    principal: DecisionResultPrincipal
    principal_references: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The principal references the evaluation read, sorted and unique: the caller's own reference intersected with the references named by every rule for the asked scope and capability (M3). Recorded so a reader can re-derive the answer without a directory.
    """

    reason: DecisionResultReason
    rule_id: typing.Optional[str] = None
    scope: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
