

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .composite_retrieved_text_node import CompositeRetrievedTextNode


class CompositeRetrievedTextNodeWithScore(UniversalBaseModel):
    node: CompositeRetrievedTextNode
    score: typing.Optional[float] = None
    class_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
