

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .abuseiam_abuse_type import AbuseiamAbuseType
from .abuseiam_cluster_evaluation_context import AbuseiamClusterEvaluationContext
from .abuseiam_evaluation_backend import AbuseiamEvaluationBackend
from .abuseiam_evaluation_status import AbuseiamEvaluationStatus
from .abuseiam_feature import AbuseiamFeature
from .abuseiam_manual_review_evaluation_info import AbuseiamManualReviewEvaluationInfo
from .abuseiam_name_value_pair import AbuseiamNameValuePair
from .abuseiam_region import AbuseiamRegion
from .abuseiam_target import AbuseiamTarget
from .abuseiam_video_review_data import AbuseiamVideoReviewData


class AbuseiamEvaluation(UniversalBaseModel):
    """
    Backends return Evaluations to AbuseIAm. One of the things Evaluations are used for is to explain Verdicts.
    """

    abuse_type: typing_extensions.Annotated[
        typing.Optional[AbuseiamAbuseType], FieldMetadata(alias="abuseType"), pydantic.Field(alias="abuseType")
    ] = None
    backend: typing.Optional[AbuseiamEvaluationBackend] = pydantic.Field(default=None)
    """
    Who creates this Evaluation. This field is required.
    """

    cluster_evaluation_context: typing_extensions.Annotated[
        typing.Optional[AbuseiamClusterEvaluationContext],
        FieldMetadata(alias="clusterEvaluationContext"),
        pydantic.Field(
            alias="clusterEvaluationContext",
            description="Extra information regarding the cluster review context where the case received the evaluation.",
        ),
    ] = None
    """
    Extra information regarding the cluster review context where the case received the evaluation.
    """

    comment: typing.Optional[str] = pydantic.Field(default=None)
    """
    Backends can choose to put some debug info in addition to abuse_type, score, and status.
    """

    feature: typing.Optional[typing.List[AbuseiamFeature]] = pydantic.Field(default=None)
    """
    A set of repeated features to allow adapters to return semi structured data. Please, prefer using feature instead of the old misc_data field since it supports richer and more structured data to be passed back.
    """

    manual_review_info: typing_extensions.Annotated[
        typing.Optional[AbuseiamManualReviewEvaluationInfo],
        FieldMetadata(alias="manualReviewInfo"),
        pydantic.Field(
            alias="manualReviewInfo",
            description="Information about the manual review, for manual review evaluations. Do NOT expect this field to be set if `backend != MANUAL_REVIEW`.",
        ),
    ] = None
    """
    Information about the manual review, for manual review evaluations. Do NOT expect this field to be set if `backend != MANUAL_REVIEW`.
    """

    misc_data: typing_extensions.Annotated[
        typing.Optional[typing.List[AbuseiamNameValuePair]],
        FieldMetadata(alias="miscData"),
        pydantic.Field(
            alias="miscData",
            description="This field is used to store miscellaneous information that Backend might provide. If you find youself here considering to use this field, please prefer using the repeated feature field below instead. It supports a richer structure for passing complex data back from the backend.",
        ),
    ] = None
    """
    This field is used to store miscellaneous information that Backend might provide. If you find youself here considering to use this field, please prefer using the repeated feature field below instead. It supports a richer structure for passing complex data back from the backend.
    """

    process_time_millisecs: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="processTimeMillisecs"),
        pydantic.Field(
            alias="processTimeMillisecs", description="Time in milliseconds when the Backend processed this Evaluation."
        ),
    ] = None
    """
    Time in milliseconds when the Backend processed this Evaluation.
    """

    processed_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="processedMicros"),
        pydantic.Field(
            alias="processedMicros", description="When the evaluation was processed by the decision script."
        ),
    ] = None
    """
    When the evaluation was processed by the decision script.
    """

    region: typing.Optional[typing.List[AbuseiamRegion]] = pydantic.Field(default=None)
    """
    The list of regions where the evaluation applies.
    """

    score: typing.Optional[float] = None
    status: typing.Optional[AbuseiamEvaluationStatus] = None
    target: typing.Optional[AbuseiamTarget] = None
    timestamp_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timestampMicros"),
        pydantic.Field(alias="timestampMicros", description="When the Evaluation was generated."),
    ] = None
    """
    When the Evaluation was generated.
    """

    user_restriction: typing_extensions.Annotated[
        typing.Optional["AbuseiamUserRestriction"],
        FieldMetadata(alias="userRestriction"),
        pydantic.Field(
            alias="userRestriction",
            description="A boolean expression tree used to define the restrictions where the verdict applies. Please use java/com/google/ccc/abuse/abuseiam/client/TakedownManager.java to evaluate this proto.",
        ),
    ] = None
    """
    A boolean expression tree used to define the restrictions where the verdict applies. Please use java/com/google/ccc/abuse/abuseiam/client/TakedownManager.java to evaluate this proto.
    """

    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Version of Backend. For rules, this string is the only way to differentiate between them.
    """

    video_review_data: typing_extensions.Annotated[
        typing.Optional[AbuseiamVideoReviewData],
        FieldMetadata(alias="videoReviewData"),
        pydantic.Field(
            alias="videoReviewData",
            description="Information about the video review, for video review evaluations. Do NOT expect this field to be set if `backend != VIDEO_REVIEW`.",
        ),
    ] = None
    """
    Information about the video review, for video review evaluations. Do NOT expect this field to be set if `backend != VIDEO_REVIEW`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .abuseiam_and_restriction import AbuseiamAndRestriction
from .abuseiam_geo_restriction import AbuseiamGeoRestriction
from .abuseiam_geo_restriction_locale import AbuseiamGeoRestrictionLocale
from .abuseiam_not_restriction import AbuseiamNotRestriction
from .abuseiam_or_restriction import AbuseiamOrRestriction
from .abuseiam_user_restriction import AbuseiamUserRestriction

update_forward_refs(
    AbuseiamEvaluation,
    AbuseiamAndRestriction=AbuseiamAndRestriction,
    AbuseiamGeoRestriction=AbuseiamGeoRestriction,
    AbuseiamGeoRestrictionLocale=AbuseiamGeoRestrictionLocale,
    AbuseiamNotRestriction=AbuseiamNotRestriction,
    AbuseiamOrRestriction=AbuseiamOrRestriction,
    AbuseiamUserRestriction=AbuseiamUserRestriction,
)
