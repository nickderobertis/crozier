

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReleaseWorkflowCapabilityFeatures(UniversalBaseModel):
    composite_upload: typing_extensions.Annotated[
        bool, FieldMetadata(alias="compositeUpload"), pydantic.Field(alias="compositeUpload")
    ]
    strict_eligible_tracker_continuation: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="strictEligibleTrackerContinuation"),
        pydantic.Field(alias="strictEligibleTrackerContinuation"),
    ]
    typed_feedback: typing_extensions.Annotated[
        bool, FieldMetadata(alias="typedFeedback"), pydantic.Field(alias="typedFeedback")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
