

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RepositoryWebrefGenericIndices(UniversalBaseModel):
    """
    Identifies the segment index for Webref SegmentTypes not covered by other *Indices messages.
    """

    index: typing.Optional[int] = pydantic.Field(default=None)
    """
    The segment index.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
