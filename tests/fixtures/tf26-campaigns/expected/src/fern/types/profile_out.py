

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ProfileOut(UniversalBaseModel):
    persona: str
    banks: typing.List[str]
    families: typing.List[str]
    typical_amount: typing.Optional[float] = None
    typical_term_months: typing.Optional[int] = None
    answers: typing.Dict[str, typing.Any]
    completed_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
