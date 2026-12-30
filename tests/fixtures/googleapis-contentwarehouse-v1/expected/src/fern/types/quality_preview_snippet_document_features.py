

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityPreviewSnippetDocumentFeatures(UniversalBaseModel):
    """
    Document related features used in snippets scoring. Next ID: 10
    """

    experimental_title_salient_terms_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="experimentalTitleSalientTermsScore"),
        pydantic.Field(alias="experimentalTitleSalientTermsScore"),
    ] = None
    leadingtext_distance_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="leadingtextDistanceScore"),
        pydantic.Field(alias="leadingtextDistanceScore"),
    ] = None
    meta_boost_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="metaBoostScore"), pydantic.Field(alias="metaBoostScore")
    ] = None
    salient_position_boost_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="salientPositionBoostScore"),
        pydantic.Field(alias="salientPositionBoostScore"),
    ] = None
    salient_terms_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="salientTermsScore"), pydantic.Field(alias="salientTermsScore")
    ] = None
    schema_org_description_boost_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="schemaOrgDescriptionBoostScore"),
        pydantic.Field(alias="schemaOrgDescriptionBoostScore"),
    ] = None
    unstable_tokens_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="unstableTokensScore"), pydantic.Field(alias="unstableTokensScore")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
