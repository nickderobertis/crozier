

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityPreviewSnippetQueryFeatures(UniversalBaseModel):
    """
    Query related features used in snippets scoring. Next ID: 7
    """

    experimental_query_title_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="experimentalQueryTitleScore"),
        pydantic.Field(alias="experimentalQueryTitleScore"),
    ] = None
    passageembed_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="passageembedScore"), pydantic.Field(alias="passageembedScore")
    ] = None
    query_has_passageembed_embeddings: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="queryHasPassageembedEmbeddings"),
        pydantic.Field(alias="queryHasPassageembedEmbeddings"),
    ] = None
    query_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="queryScore"), pydantic.Field(alias="queryScore")
    ] = None
    radish_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="radishScore"), pydantic.Field(alias="radishScore")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
