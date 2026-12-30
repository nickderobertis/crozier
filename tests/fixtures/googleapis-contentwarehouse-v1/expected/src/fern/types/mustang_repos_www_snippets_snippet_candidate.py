

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mustang_repos_www_snippets_candidate_feature import MustangReposWwwSnippetsCandidateFeature


class MustangReposWwwSnippetsSnippetCandidate(UniversalBaseModel):
    """
    This message contains features for candidates at the chooser level. For each snippet candidate, we also log the final score as the last candidate feature.
    """

    data_source_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dataSourceType"),
        pydantic.Field(
            alias="dataSourceType", description="data_source_type corresponds to the ChosenSnippet::SnippetType enum."
        ),
    ] = None
    """
    data_source_type corresponds to the ChosenSnippet::SnippetType enum.
    """

    features: typing.Optional[typing.List[MustangReposWwwSnippetsCandidateFeature]] = None
    text: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
