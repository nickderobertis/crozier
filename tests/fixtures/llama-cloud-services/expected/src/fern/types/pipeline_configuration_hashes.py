

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PipelineConfigurationHashes(UniversalBaseModel):
    """
    Hashes for the configuration of a pipeline.
    """

    embedding_config_hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    Hash of the embedding config.
    """

    parsing_config_hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    Hash of the llama parse parameters.
    """

    transform_config_hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    Hash of the transform config.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
