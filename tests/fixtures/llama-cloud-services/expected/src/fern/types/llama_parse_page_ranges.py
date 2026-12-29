

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LlamaParsePageRanges(UniversalBaseModel):
    max_pages: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum number of pages to process
    """

    target_pages: typing.Optional[str] = pydantic.Field(default=None)
    """
    Specific pages to process (e.g., '1,3,5-10')
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
