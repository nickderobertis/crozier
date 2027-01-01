

from __future__ import annotations

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .blueprint_job_event import BlueprintJobEvent
from .blueprint_job_id import BlueprintJobId
from .caller_identity import CallerIdentity


class CommonBlueprintJobFields(UniversalBaseModel):
    id: typing.Optional[BlueprintJobId] = None
    events: typing.Optional[typing.List[BlueprintJobEvent]] = None
    triggered_at: typing.Optional[dt.datetime] = None
    created_by: typing.Optional[CallerIdentity] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(CommonBlueprintJobFields)
