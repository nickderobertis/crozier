

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class JointTrace(UniversalBaseModel):
    combined_candidates: int
    explicit_seeds: int
    graph_candidates: int
    lexical_candidates: int
    rescored_candidates: int
    retained_seeds: int
    retrieval_seeds: int
    semantic_candidates: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
