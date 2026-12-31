

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audit_log_retrieve_change_details_item_new import AuditLogRetrieveChangeDetailsItemNew
from .audit_log_retrieve_change_details_item_old import AuditLogRetrieveChangeDetailsItemOld


class AuditLogRetrieveChangeDetailsItem(UniversalBaseModel):
    field: typing.Optional[str] = None
    old: typing.Optional[AuditLogRetrieveChangeDetailsItemOld] = None
    new: typing.Optional[AuditLogRetrieveChangeDetailsItemNew] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
