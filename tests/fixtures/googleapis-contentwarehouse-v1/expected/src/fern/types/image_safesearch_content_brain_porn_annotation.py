

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImageSafesearchContentBrainPornAnnotation(UniversalBaseModel):
    """
    Don't change the field names. The names are used as sparse feature labels in client projects.
    """

    child_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="childScore"),
        pydantic.Field(
            alias="childScore", description="The probability that the youngest person in the image is a child."
        ),
    ] = None
    """
    The probability that the youngest person in the image is a child.
    """

    csai_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="csaiScore"),
        pydantic.Field(
            alias="csaiScore", description="This score correlates with potential child abuse. Google confidential!"
        ),
    ] = None
    """
    This score correlates with potential child abuse. Google confidential!
    """

    csam_a1score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="csamA1Score"),
        pydantic.Field(alias="csamA1Score", description="Experimental score. Do not use. Google confidential!"),
    ] = None
    """
    Experimental score. Do not use. Google confidential!
    """

    csam_age_indeterminate_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="csamAgeIndeterminateScore"),
        pydantic.Field(
            alias="csamAgeIndeterminateScore", description="Experimental score. Do not use. Google confidential!"
        ),
    ] = None
    """
    Experimental score. Do not use. Google confidential!
    """

    iu_inappropriate_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="iuInappropriateScore"),
        pydantic.Field(
            alias="iuInappropriateScore",
            description="This field contains the probability that an image is inappropriate for Images Universal, according to this policy: go/iupolicy.",
        ),
    ] = None
    """
    This field contains the probability that an image is inappropriate for Images Universal, according to this policy: go/iupolicy.
    """

    medical_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="medicalScore"), pydantic.Field(alias="medicalScore")
    ] = None
    pedo_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="pedoScore"), pydantic.Field(alias="pedoScore")
    ] = None
    porn_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="pornScore"), pydantic.Field(alias="pornScore")
    ] = None
    racy_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="racyScore"),
        pydantic.Field(alias="racyScore", description="This score is related to an image being sexually suggestive."),
    ] = None
    """
    This score is related to an image being sexually suggestive.
    """

    semantic_sexualization_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="semanticSexualizationScore"),
        pydantic.Field(
            alias="semanticSexualizationScore",
            description="This score is related to racy/sexual images where scores have semantic meaning from 0 to 1.",
        ),
    ] = None
    """
    This score is related to racy/sexual images where scores have semantic meaning from 0 to 1.
    """

    spoof_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="spoofScore"), pydantic.Field(alias="spoofScore")
    ] = None
    version: typing.Optional[str] = None
    violence_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="violenceScore"), pydantic.Field(alias="violenceScore")
    ] = None
    yt_porn_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="ytPornScore"),
        pydantic.Field(
            alias="ytPornScore",
            description="Deprecated, use porn_score instead. The most recent model version does not produce this anymore.",
        ),
    ] = None
    """
    Deprecated, use porn_score instead. The most recent model version does not produce this anymore.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
