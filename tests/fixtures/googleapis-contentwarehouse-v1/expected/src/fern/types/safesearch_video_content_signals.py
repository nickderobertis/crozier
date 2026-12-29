

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .safesearch_video_classifier_output import SafesearchVideoClassifierOutput
from .safesearch_video_content_signals_multi_label_classification_info import (
    SafesearchVideoContentSignalsMultiLabelClassificationInfo,
)
from .safesearch_video_content_signals_version_tag import SafesearchVideoContentSignalsVersionTag


class SafesearchVideoContentSignals(UniversalBaseModel):
    """
    SafeSearch video content classification scores are computed based on go/golden7 video features. To access these scores see the library at: google3/quality/safesearch/video/api/video_score_info.h Next ID: 6
    """

    internal_multi_label_classification: typing_extensions.Annotated[
        typing.Optional[SafesearchVideoContentSignalsMultiLabelClassificationInfo],
        FieldMetadata(alias="internalMultiLabelClassification"),
        pydantic.Field(alias="internalMultiLabelClassification"),
    ] = None
    is_abuse_with_high_confidence: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isAbuseWithHighConfidence"),
        pydantic.Field(
            alias="isAbuseWithHighConfidence",
            description="This is used by Amarna to determine whether it should notify Raffia for immediate reprocessing. This field will be generated in Amarna's image_metadata corpus and exported to references_video_search corpus and written to ExportState.module_state.critical_metadata_checksum for determining whether Amarna should immediately notify Raffia whenever is_abuse_with_high_confidence's value changes.",
        ),
    ] = None
    """
    This is used by Amarna to determine whether it should notify Raffia for immediate reprocessing. This field will be generated in Amarna's image_metadata corpus and exported to references_video_search corpus and written to ExportState.module_state.critical_metadata_checksum for determining whether Amarna should immediately notify Raffia whenever is_abuse_with_high_confidence's value changes.
    """

    scores: typing.Optional[typing.Dict[str, float]] = None
    version_tag: typing_extensions.Annotated[
        typing.Optional[SafesearchVideoContentSignalsVersionTag],
        FieldMetadata(alias="versionTag"),
        pydantic.Field(alias="versionTag"),
    ] = None
    video_classifier_output: typing_extensions.Annotated[
        typing.Optional[SafesearchVideoClassifierOutput],
        FieldMetadata(alias="videoClassifierOutput"),
        pydantic.Field(
            alias="videoClassifierOutput", description="Output of all SafeSearch video classifiers in Amarna."
        ),
    ] = None
    """
    Output of all SafeSearch video classifiers in Amarna.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
