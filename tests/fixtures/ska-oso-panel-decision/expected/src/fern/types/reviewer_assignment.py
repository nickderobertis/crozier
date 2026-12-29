

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .reviewer_status import ReviewerStatus


class ReviewerAssignment(UniversalBaseModel):
    reviewer_id: str
    assigned_on: typing.Optional[dt.datetime] = None
    status: typing.Optional[ReviewerStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
