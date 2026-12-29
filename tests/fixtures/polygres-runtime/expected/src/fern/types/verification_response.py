

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .verification_check import VerificationCheck


class VerificationResponse(UniversalBaseModel):
    checked_at: dt.datetime
    checks: typing.List[VerificationCheck]
    collection_id: str
    collection_name: str
    request_id: str
    verified: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
