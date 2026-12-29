

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .alert_kind import AlertKind
from .alert_severity import AlertSeverity


class Alert(UniversalBaseModel):
    id: typing.Optional[int] = None
    rule_id: typing.Optional[str] = None
    rule_version: typing.Optional[int] = None
    kind: typing.Optional[AlertKind] = None
    severity: typing.Optional[AlertSeverity] = None
    opened_at: typing.Optional[dt.datetime] = None
    resolved_at: typing.Optional[dt.datetime] = None
    acknowledged_at: typing.Optional[dt.datetime] = None
    acknowledged_by: typing.Optional[str] = None
    acknowledgment_note: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
