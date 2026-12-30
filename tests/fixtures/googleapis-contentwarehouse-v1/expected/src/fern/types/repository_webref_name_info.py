

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_aggregated_entity_name_scores import RepositoryWebrefAggregatedEntityNameScores
from .repository_webref_annotated_category_info import RepositoryWebrefAnnotatedCategoryInfo
from .repository_webref_entity_name_source import RepositoryWebrefEntityNameSource
from .repository_webref_lightweight_tokens_per_name_lightweight_token import (
    RepositoryWebrefLightweightTokensPerNameLightweightToken,
)
from .repository_webref_localized_string import RepositoryWebrefLocalizedString
from .repository_webref_name_debug_info import RepositoryWebrefNameDebugInfo
from .repository_webref_name_scores import RepositoryWebrefNameScores
from .repository_webref_universal_ngram_data import RepositoryWebrefUniversalNgramData


class RepositoryWebrefNameInfo(UniversalBaseModel):
    """
    Represents all information we have about a specific/localized name. Next available tag: 13. NOTE: If you add a field to the NameInfo proto and wish to retain it *after* the GlobalNameInfo merging steps in //r/w/enricher/pipeline:topic-enricher-flume-main then the appropriate combining logic for turning a flume stream of NameInfo protos into a single NameInfo must be updated with the new field in mind, in either or both of CombineContextNameInfosFn/CombineNameInfosFn. If not, the newly added field will be ignored during the merging steps (presumably because it is a transient field or a debug field that is not necessary to be retained).
    """

    aggregated_scores: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefAggregatedEntityNameScores],
        FieldMetadata(alias="aggregatedScores"),
        pydantic.Field(alias="aggregatedScores", description="The score aggregated from all sources."),
    ] = None
    """
    The score aggregated from all sources.
    """

    annotated_category: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefAnnotatedCategoryInfo]],
        FieldMetadata(alias="annotatedCategory"),
        pydantic.Field(alias="annotatedCategory", description="Information on categories annotated on the range."),
    ] = None
    """
    Information on categories annotated on the range.
    """

    debug_details: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefNameDebugInfo]],
        FieldMetadata(alias="debugDetails"),
        pydantic.Field(
            alias="debugDetails",
            description="DEBUG ONLY: stores a list of queries with per-candidate scores about signals used for prior learning.",
        ),
    ] = None
    """
    DEBUG ONLY: stores a list of queries with per-candidate scores about signals used for prior learning.
    """

    include_in_model: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="includeInModel"),
        pydantic.Field(
            alias="includeInModel",
            description="Field which decides if this NameInfo should be included in model creation.",
        ),
    ] = None
    """
    Field which decides if this NameInfo should be included in model creation.
    """

    name: typing.Optional[RepositoryWebrefLocalizedString] = pydantic.Field(default=None)
    """
    The specific name to which this information applies.
    """

    ngram_data: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefUniversalNgramData],
        FieldMetadata(alias="ngramData"),
        pydantic.Field(alias="ngramData", description="N-gram data (e.g. n-gram IDF)."),
    ] = None
    """
    N-gram data (e.g. n-gram IDF).
    """

    per_name_lightweight_token: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefLightweightTokensPerNameLightweightToken],
        FieldMetadata(alias="perNameLightweightToken"),
        pydantic.Field(
            alias="perNameLightweightToken", description="Lightweight token semantic metadata for inflected name."
        ),
    ] = None
    """
    Lightweight token semantic metadata for inflected name.
    """

    scores: typing.Optional[RepositoryWebrefNameScores] = pydantic.Field(default=None)
    """
    The name-specific scores. These scores only depend on the name and are independent of the entity.
    """

    source: typing.Optional[typing.List[RepositoryWebrefEntityNameSource]] = pydantic.Field(default=None)
    """
    The per-source scores.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
