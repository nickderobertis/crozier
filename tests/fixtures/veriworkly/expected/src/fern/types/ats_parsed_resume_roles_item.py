

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ats_parsed_date import AtsParsedDate


class AtsParsedResumeRolesItem(UniversalBaseModel):
    title: typing.Optional[str] = None
    employer: typing.Optional[str] = None
    current: typing.Optional[bool] = None
    start: typing.Optional[AtsParsedDate] = None
    end: typing.Optional[AtsParsedDate] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
