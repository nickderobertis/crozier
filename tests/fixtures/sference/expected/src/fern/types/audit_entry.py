

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audit_entry_detail_value import AuditEntryDetailValue


class AuditEntry(UniversalBaseModel):
    id: str
    created_at: dt.datetime
    actor_email: str
    action: str
    target_type: str
    target_label: str
    department_id: typing.Optional[str] = None
    detail: typing.Optional[typing.Dict[str, typing.Optional[AuditEntryDetailValue]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
