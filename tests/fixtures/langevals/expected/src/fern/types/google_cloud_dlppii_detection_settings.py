

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_dlp_info_types import GoogleCloudDlpInfoTypes
from .google_cloud_dlppii_detection_settings_min_likelihood import GoogleCloudDlppiiDetectionSettingsMinLikelihood


class GoogleCloudDlppiiDetectionSettings(UniversalBaseModel):
    info_types: typing.Optional[GoogleCloudDlpInfoTypes] = pydantic.Field(default=None)
    """
    The types of PII to check for in the input.
    """

    min_likelihood: typing.Optional[GoogleCloudDlppiiDetectionSettingsMinLikelihood] = pydantic.Field(default=None)
    """
    The minimum confidence required for failing the evaluation on a PII match.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
