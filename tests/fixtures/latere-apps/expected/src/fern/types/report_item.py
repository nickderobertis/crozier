

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .admin_app import AdminApp
from .admin_owner import AdminOwner
from .report_item_state import ReportItemState


class ReportItem(UniversalBaseModel):
    """
    One report as the review reads it.
    """

    address: str
    app: typing.Optional[AdminApp] = None
    decision: typing.Optional[typing.Dict[str, typing.Any]] = None
    email: typing.Optional[str] = None
    explanation: str
    id: str
    kind: str
    law: typing.Optional[str] = None
    listing_state: typing.Optional[str] = None
    name: typing.Optional[str] = None
    notices: typing.List[str]
    other_reports: typing.List[typing.Dict[str, typing.Any]]
    owner: typing.Optional[AdminOwner] = None
    reason: str
    received_at: dt.datetime
    state: ReportItemState
    urgent: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
