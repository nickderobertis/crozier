

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .retriever_pipeline import RetrieverPipeline


class RetrieverCreate(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    A name for the retriever tool. Will default to the pipeline name if not provided.
    """

    pipelines: typing.Optional[typing.List[RetrieverPipeline]] = pydantic.Field(default=None)
    """
    The pipelines this retriever uses.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(RetrieverCreate)
