

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invite_item_status import InviteItemStatus


class InviteItem(UniversalBaseModel):
    id: str
    email: str
    department_id: typing.Optional[str] = None
    invited_by_email: typing.Optional[str] = None
    created_at: dt.datetime
    expires_at: dt.datetime
    status: InviteItemStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
