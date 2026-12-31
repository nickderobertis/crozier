

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ats_parsed_date import AtsParsedDate
from .ats_parsed_resume_education_item_level import AtsParsedResumeEducationItemLevel


class AtsParsedResumeEducationItem(UniversalBaseModel):
    school: typing.Optional[str] = None
    credential: typing.Optional[str] = None
    level: typing.Optional[AtsParsedResumeEducationItemLevel] = None
    end: typing.Optional[AtsParsedDate] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
