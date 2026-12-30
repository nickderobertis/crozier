

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .approval_result_authority import ApprovalResultAuthority
from .approval_result_state import ApprovalResultState


class ApprovalResult(UniversalBaseModel):
    """
    The authoritative state of a one-person approval.
    """

    approval_ref: str
    authority: ApprovalResultAuthority
    capability: str
    contract_generation: int
    deadline: dt.datetime
    decision_ref: str
    person: typing.Optional[str] = pydantic.Field(default=None)
    """
    Who acted, on an approval a person resolved. Absent where nobody acted.
    """

    requested_at: dt.datetime
    resolution_reason: typing.Optional[str] = None
    resolved_at: typing.Optional[dt.datetime] = None
    scope: str
    state: ApprovalResultState

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
