

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .annotation_type import AnnotationType
from .url_citation import UrlCitation


class Annotation(UniversalBaseModel):
    type: AnnotationType = pydantic.Field()
    """
    The type of the URL citation. Always `url_citation`.
    """

    url_citation: UrlCitation = pydantic.Field()
    """
    A URL citation when using web search.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
