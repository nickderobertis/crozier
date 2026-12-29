

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .re_ranker_type import ReRankerType


class ReRankConfig(UniversalBaseModel):
    top_n: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of nodes to retrieve after reranking over retrieved nodes from all retrieval tools.
    """

    type: typing.Optional[ReRankerType] = pydantic.Field(default=None)
    """
    The type of reranker to use.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
