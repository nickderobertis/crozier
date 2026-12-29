

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_preview_snippet_radish_features import QualityPreviewSnippetRadishFeatures


class QualityPreviewSnippetExperimentalFeatures(UniversalBaseModel):
    is_likely_homepage: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isLikelyHomepage"), pydantic.Field(alias="isLikelyHomepage")
    ] = None
    num_query_items: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numQueryItems"), pydantic.Field(alias="numQueryItems")
    ] = None
    num_tidbits: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numTidbits"), pydantic.Field(alias="numTidbits")
    ] = None
    num_visible_tokens: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numVisibleTokens"), pydantic.Field(alias="numVisibleTokens")
    ] = None
    radish: typing.Optional[QualityPreviewSnippetRadishFeatures] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
