

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .source_scoring_config_source_importance import SourceScoringConfigSourceImportance


class SourceScoringConfig(UniversalBaseModel):
    """
    Set the scoring configuration. This allows modifying the ranking of results for a source.
    """

    source_importance: typing_extensions.Annotated[
        typing.Optional[SourceScoringConfigSourceImportance],
        FieldMetadata(alias="sourceImportance"),
        pydantic.Field(alias="sourceImportance", description="Importance of the source."),
    ] = None
    """
    Importance of the source.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
