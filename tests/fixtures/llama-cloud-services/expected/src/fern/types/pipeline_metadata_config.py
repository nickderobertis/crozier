

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PipelineMetadataConfig(UniversalBaseModel):
    excluded_embed_metadata_keys: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of metadata keys to exclude from embeddings
    """

    excluded_llm_metadata_keys: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of metadata keys to exclude from LLM during retrieval
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
