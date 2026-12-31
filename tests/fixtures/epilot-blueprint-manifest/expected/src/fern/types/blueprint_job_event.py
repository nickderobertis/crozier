

from __future__ import annotations

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .blueprint_job_event_data import BlueprintJobEventData
from .blueprint_job_event_level import BlueprintJobEventLevel
from .formatted_error import FormattedError


class BlueprintJobEvent(UniversalBaseModel):
    timestamp: typing.Optional[dt.datetime] = None
    message: typing.Optional[str] = None
    errors: typing.Optional[typing.List[FormattedError]] = None
    level: typing.Optional[BlueprintJobEventLevel] = None
    data: typing.Optional[BlueprintJobEventData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(BlueprintJobEvent)
