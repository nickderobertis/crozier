

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drishti_vesper_user_report_human_label import DrishtiVesperUserReportHumanLabel
from .drishti_vesper_user_report_model_score import DrishtiVesperUserReportModelScore
from .drishti_vesper_user_report_user_reported_thumbnail_report_type import (
    DrishtiVesperUserReportUserReportedThumbnailReportType,
)
from .drishti_vesper_user_report_user_reported_thumbnail_use_case import (
    DrishtiVesperUserReportUserReportedThumbnailUseCase,
)


class DrishtiVesperUserReportUserReportedThumbnail(UniversalBaseModel):
    """
    Proto holding values for user reported thumbnails. Next id: 12
    """

    dense_features: typing_extensions.Annotated[
        typing.Optional[typing.List[float]], FieldMetadata(alias="denseFeatures"), pydantic.Field(alias="denseFeatures")
    ] = None
    duration: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of days in which volume is calculated.
    """

    human_label: typing_extensions.Annotated[
        typing.Optional[DrishtiVesperUserReportHumanLabel],
        FieldMetadata(alias="humanLabel"),
        pydantic.Field(alias="humanLabel"),
    ] = None
    impressions: typing.Optional[int] = pydantic.Field(default=None)
    """
    Daily aggregared impressions for the reported video.
    """

    need_human_label: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="needHumanLabel"),
        pydantic.Field(alias="needHumanLabel", description="Whether the thumbnail needs a human label."),
    ] = None
    """
    Whether the thumbnail needs a human label.
    """

    raw_human_labels: typing_extensions.Annotated[
        typing.Optional[typing.List[DrishtiVesperUserReportHumanLabel]],
        FieldMetadata(alias="rawHumanLabels"),
        pydantic.Field(alias="rawHumanLabels"),
    ] = None
    report_score: typing_extensions.Annotated[
        typing.Optional[DrishtiVesperUserReportModelScore],
        FieldMetadata(alias="reportScore"),
        pydantic.Field(alias="reportScore"),
    ] = None
    report_type: typing_extensions.Annotated[
        typing.Optional[DrishtiVesperUserReportUserReportedThumbnailReportType],
        FieldMetadata(alias="reportType"),
        pydantic.Field(alias="reportType"),
    ] = None
    score: typing.Optional[DrishtiVesperUserReportModelScore] = None
    use_case: typing_extensions.Annotated[
        typing.Optional[DrishtiVesperUserReportUserReportedThumbnailUseCase],
        FieldMetadata(alias="useCase"),
        pydantic.Field(alias="useCase"),
    ] = None
    volume: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of reports.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
