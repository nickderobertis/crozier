

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityPreviewSnippetQualityFeatures(UniversalBaseModel):
    """
    Quality related features used in snippets scoring. Next ID: 10
    """

    foreign_meta_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="foreignMetaScore"), pydantic.Field(alias="foreignMetaScore")
    ] = None
    hidden_ratio_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="hiddenRatioScore"), pydantic.Field(alias="hiddenRatioScore")
    ] = None
    num_tidbits_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="numTidbitsScore"), pydantic.Field(alias="numTidbitsScore")
    ] = None
    num_visible_tokens_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numVisibleTokensScore"),
        pydantic.Field(alias="numVisibleTokensScore"),
    ] = None
    outlink_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="outlinkScore"), pydantic.Field(alias="outlinkScore")
    ] = None
    redundancy_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="redundancyScore"), pydantic.Field(alias="redundancyScore")
    ] = None
    sentence_start_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="sentenceStartScore"), pydantic.Field(alias="sentenceStartScore")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
