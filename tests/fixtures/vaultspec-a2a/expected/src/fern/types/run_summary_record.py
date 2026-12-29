

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .approval_status import ApprovalStatus
from .repair_status import RepairStatus
from .thread_status import ThreadStatus


class RunSummaryRecord(UniversalBaseModel):
    """
    One run as the history reading reports it: identity plus its projection.

    Deliberately wider than :class:`ActiveRunRecord`, and deliberately a
    SEPARATE model rather than fields added to it. Discovery answers the narrow
    question "which runs are live, and where do I bind a viewer" and its shape is
    certified byte-for-byte; a reader of history is asking what happened, and
    needs the facts that distinguish a healthy run from a degraded one.

    Every field here is one the list service already resolves - the degradation
    projections in particular are its reading of checkpoint authority and stale
    approval pointers, not a restatement of stored columns - so nothing is
    invented that the projection cannot fill.
    """

    run_id: str
    status: ThreadStatus
    feature_tag: typing.Optional[str] = None
    title: typing.Optional[str] = None
    nickname: typing.Optional[str] = None
    team_preset: typing.Optional[str] = None
    repair_status: typing.Optional[RepairStatus] = None
    execution_readiness: typing.Optional[RepairStatus] = None
    approval_status: typing.Optional[ApprovalStatus] = None
    approval_request_id: typing.Optional[str] = None
    created_at: dt.datetime
    updated_at: dt.datetime
    source_branch: typing.Optional[str] = None
    callee: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
