

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RepositoryWebrefEntityDebugInfo(UniversalBaseModel):
    """
    Provides some debug info for the entity. This data shown to engineers (for debugging) and to raters (so it ultimately impacts eval metrics), but is also used to train ML models (see below). IMPORTANT: Despite the proto naming, this data has production quality impact. The data below is mostly human-readable text that is useful to help engineers with debugging. However the text is also used as input to machine-learned natural language processing models, which are used in production Webref.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human-readable description of the entity. This can range from brief, machine-generated notes to lengthy human-written paragraphs from Wikipedia.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    The language (III LanguageCode) of the `title` and `description` fields.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Internal score to merge debug info. should not set in final entityjoins.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    A short human-readable name/title of the entity, similar to what is displayed at the top of a Hume page. Suitable to be displayed in a list.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Link to a page with more information about the entity (internal Hume page, external Wikipedia page, etc.).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
