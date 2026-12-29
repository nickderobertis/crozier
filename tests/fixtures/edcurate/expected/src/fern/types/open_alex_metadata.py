

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OpenAlexMetadata(UniversalBaseModel):
    """
    Metadata from OpenAlex works results.
    """

    authors: typing.Optional[typing.List[str]] = None
    journal: typing.Optional[str] = None
    citation_count: typing.Optional[int] = None
    doi: typing.Optional[str] = None
    published_date: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
