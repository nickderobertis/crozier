

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .derived_run_reference_derivation_type import DerivedRunReferenceDerivationType
from .headline_measurement import HeadlineMeasurement
from .run_status import RunStatus


class DerivedRunReference(UniversalBaseModel):
    """
    One child run derived from the parent currently being viewed.

    A child is any run whose timeline parent is this run: created via
    ``replace-agent`` (``derivation_type == "replace_agent"``),
    ``fork-at-round`` (``"fork_at_round"``), or
    ``cross-run-replace-agent`` with this run as source A
    (``"cross_run_replace_agent"``). Source-B-only usage is not represented.
    ``after_round`` is the fork boundary and ``rounds_after`` the number of
    new rounds the child plays past it.
    """

    run_id: str
    derivation_type: DerivedRunReferenceDerivationType
    after_round: int
    rounds_after: int
    replaced_agent_id: typing.Optional[str] = None
    replacement_model: typing.Optional[str] = None
    replacement_provider: typing.Optional[str] = None
    imported_model: typing.Optional[str] = None
    imported_provider: typing.Optional[str] = None
    source_b_run_id: typing.Optional[str] = None
    source_b_round_end: typing.Optional[int] = None
    created_at: dt.datetime
    status: RunStatus
    current_round: int
    target_round_count: typing.Optional[int] = None
    total_messages: int
    total_cost_usd: float
    labels: typing.List[str]
    has_evaluation: bool
    headline_measurements: typing.List[HeadlineMeasurement]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
