

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StageEvent(UniversalBaseModel):
    """
    One entry in an application's status timeline. `at` is server-set (UTC offset on wire).
    """

    at: dt.datetime
    note: typing.Optional[str] = None
    stage: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
