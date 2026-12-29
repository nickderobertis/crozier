

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1suggest_trials_response_study_state import GoogleCloudMlV1SuggestTrialsResponseStudyState
from .google_cloud_ml_v1trial import GoogleCloudMlV1Trial


class GoogleCloudMlV1SuggestTrialsResponse(UniversalBaseModel):
    """
    This message will be placed in the response field of a completed google.longrunning.Operation associated with a SuggestTrials request.
    """

    end_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTime"),
        pydantic.Field(alias="endTime", description="The time at which operation processing completed."),
    ] = None
    """
    The time at which operation processing completed.
    """

    start_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTime"),
        pydantic.Field(alias="startTime", description="The time at which the operation was started."),
    ] = None
    """
    The time at which the operation was started.
    """

    study_state: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1SuggestTrialsResponseStudyState],
        FieldMetadata(alias="studyState"),
        pydantic.Field(alias="studyState", description="The state of the study."),
    ] = None
    """
    The state of the study.
    """

    trials: typing.Optional[typing.List[GoogleCloudMlV1Trial]] = pydantic.Field(default=None)
    """
    A list of trials.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
