

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .source import Source
from .source_crowding_config import SourceCrowdingConfig
from .source_scoring_config import SourceScoringConfig


class SourceConfig(UniversalBaseModel):
    """
    Configurations for a source while processing a Search or Suggest request.
    """

    crowding_config: typing_extensions.Annotated[
        typing.Optional[SourceCrowdingConfig],
        FieldMetadata(alias="crowdingConfig"),
        pydantic.Field(alias="crowdingConfig", description="The crowding configuration for the source."),
    ] = None
    """
    The crowding configuration for the source.
    """

    scoring_config: typing_extensions.Annotated[
        typing.Optional[SourceScoringConfig],
        FieldMetadata(alias="scoringConfig"),
        pydantic.Field(alias="scoringConfig", description="The scoring configuration for the source."),
    ] = None
    """
    The scoring configuration for the source.
    """

    source: typing.Optional[Source] = pydantic.Field(default=None)
    """
    The source for which this configuration is to be used.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
