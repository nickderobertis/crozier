

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_salient_terms_doc_data_language import QualitySalientTermsDocDataLanguage
from .quality_salient_terms_signal_data import QualitySalientTermsSignalData


class QualitySalientTermsDocData(UniversalBaseModel):
    """
    DocData contains additional salient-term-set-level information that complements a SalientTermSet.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    confidence is a measurement of how much data we had to compute the SalientTermSet. Range: [0.0, 1.0]
    """

    head_volume_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="headVolumeRatio"),
        pydantic.Field(
            alias="headVolumeRatio",
            description="head_volume_ratio is the ratio of the sum of term frequency of the top K terms over the volume of all terms. Range: [0.0, 1.0]. K is defined by Accumulator2Params::head_size.",
        ),
    ] = None
    """
    head_volume_ratio is the ratio of the sum of term frequency of the top K terms over the volume of all terms. Range: [0.0, 1.0]. K is defined by Accumulator2Params::head_size.
    """

    language: typing.Optional[QualitySalientTermsDocDataLanguage] = pydantic.Field(default=None)
    """
    language is the main language of this SalientTermSet.
    """

    signal_data: typing_extensions.Annotated[
        typing.Optional[typing.List[QualitySalientTermsSignalData]],
        FieldMetadata(alias="signalData"),
        pydantic.Field(
            alias="signalData",
            description="signal_data contains signal-specific (e.g., body, anchors, clicks) data for this SalientTermSet.",
        ),
    ] = None
    """
    signal_data contains signal-specific (e.g., body, anchors, clicks) data for this SalientTermSet.
    """

    virtual_volume: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="virtualVolume"),
        pydantic.Field(
            alias="virtualVolume",
            description="virtual_volume is a measurement of how much data we had to compute the SalientTermSet. Range: [0.0, +infinity)].",
        ),
    ] = None
    """
    virtual_volume is a measurement of how much data we had to compute the SalientTermSet. Range: [0.0, +infinity)].
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
