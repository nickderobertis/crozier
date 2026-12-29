

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dispute_reason import DisputeReason
from .dispute_status import DisputeStatus


class Dispute(UniversalBaseModel):
    id: typing.Optional[str] = None
    charge_id: typing.Optional[str] = None
    amount: typing.Optional[int] = None
    currency: typing.Optional[str] = None
    status: typing.Optional[DisputeStatus] = None
    reason: typing.Optional[DisputeReason] = None
    evidence_due_by: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Deadline for submitting evidence
    """

    network_reason_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Card network dispute reason code
    """

    created_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
