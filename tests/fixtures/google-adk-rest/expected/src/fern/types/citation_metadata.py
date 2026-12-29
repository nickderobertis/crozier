

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .citation import Citation


class CitationMetadata(UniversalBaseModel):
    """
    Citation information when the model quotes another source.
    """

    citations: typing.Optional[typing.List[Citation]] = pydantic.Field(default=None)
    """
    Contains citation information when the model directly quotes, at
          length, from another source. Can include traditional websites and code
          repositories.
          
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
