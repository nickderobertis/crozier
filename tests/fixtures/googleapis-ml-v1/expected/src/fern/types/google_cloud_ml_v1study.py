

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1study_config import GoogleCloudMlV1StudyConfig
from .google_cloud_ml_v1study_state import GoogleCloudMlV1StudyState


class GoogleCloudMlV1Study(UniversalBaseModel):
    """
    A message representing a Study.
    """

    create_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createTime"),
        pydantic.Field(alias="createTime", description="Output only. Time at which the study was created."),
    ] = None
    """
    Output only. Time at which the study was created.
    """

    inactive_reason: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inactiveReason"),
        pydantic.Field(
            alias="inactiveReason",
            description="Output only. A human readable reason why the Study is inactive. This should be empty if a study is ACTIVE or COMPLETED.",
        ),
    ] = None
    """
    Output only. A human readable reason why the Study is inactive. This should be empty if a study is ACTIVE or COMPLETED.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Output only. The name of a study.
    """

    state: typing.Optional[GoogleCloudMlV1StudyState] = pydantic.Field(default=None)
    """
    Output only. The detailed state of a study.
    """

    study_config: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1StudyConfig],
        FieldMetadata(alias="studyConfig"),
        pydantic.Field(alias="studyConfig", description="Required. Configuration of the study."),
    ] = None
    """
    Required. Configuration of the study.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(GoogleCloudMlV1Study)
