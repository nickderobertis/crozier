

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .preset_retrieval_params import PresetRetrievalParams


class RetrieverPipeline(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A name for the retriever tool. Will default to the pipeline name if not provided.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A description of the retriever tool.
    """

    pipeline_id: str = pydantic.Field()
    """
    The ID of the pipeline this tool uses.
    """

    preset_retrieval_parameters: typing.Optional[PresetRetrievalParams] = pydantic.Field(default=None)
    """
    Parameters for retrieval configuration.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(RetrieverPipeline)
