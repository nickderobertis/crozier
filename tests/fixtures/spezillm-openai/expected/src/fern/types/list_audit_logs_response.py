

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audit_log import AuditLog
from .list_audit_logs_response_object import ListAuditLogsResponseObject


class ListAuditLogsResponse(UniversalBaseModel):
    object: ListAuditLogsResponseObject
    data: typing.List[AuditLog]
    first_id: str
    last_id: str
    has_more: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
