

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ats_converted_resume_basics import AtsConvertedResumeBasics
from .ats_converted_resume_links_item import AtsConvertedResumeLinksItem


class AtsConvertedResume(UniversalBaseModel):
    """
    AI-extracted resume fields. Every field defaults to an empty string/array when not explicitly present in the source text — nothing is invented.
    """

    basics: typing.Optional[AtsConvertedResumeBasics] = None
    links: typing.Optional[typing.List[AtsConvertedResumeLinksItem]] = None
    summary: typing.Optional[str] = None
    experience: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    education: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    projects: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    skills: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
