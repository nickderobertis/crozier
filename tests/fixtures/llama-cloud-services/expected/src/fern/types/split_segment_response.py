

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SplitSegmentResponse(UniversalBaseModel):
    """
    A segment of the split document.
    """

    category: str = pydantic.Field()
    """
    Category name this split belongs to.
    """

    pages: typing.List[int] = pydantic.Field()
    """
    1-indexed page numbers in this split.
    """

    confidence_category: str = pydantic.Field()
    """
    Categorical confidence level. Valid values are: high, medium, low.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
