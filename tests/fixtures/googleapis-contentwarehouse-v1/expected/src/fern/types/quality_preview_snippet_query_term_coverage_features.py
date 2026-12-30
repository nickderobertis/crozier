

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityPreviewSnippetQueryTermCoverageFeatures(UniversalBaseModel):
    """
    Snippet query term coverage features.
    """

    snippet_query_term_coverage: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="snippetQueryTermCoverage"),
        pydantic.Field(alias="snippetQueryTermCoverage"),
    ] = None
    title_query_term_coverage: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="titleQueryTermCoverage"),
        pydantic.Field(alias="titleQueryTermCoverage"),
    ] = None
    title_snippet_query_term_coverage: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="titleSnippetQueryTermCoverage"),
        pydantic.Field(alias="titleSnippetQueryTermCoverage"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
