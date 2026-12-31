

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .operation_failure_code import OperationFailureCode
from .stage_status import StageStatus
from .tracker_id import TrackerId
from .workflow_failure import WorkflowFailure


class UploadTrackerResult(UniversalBaseModel):
    client_failure_code: typing_extensions.Annotated[
        typing.Optional[OperationFailureCode],
        FieldMetadata(alias="clientFailureCode"),
        pydantic.Field(alias="clientFailureCode"),
    ] = None
    client_injected: typing_extensions.Annotated[
        bool, FieldMetadata(alias="clientInjected"), pydantic.Field(alias="clientInjected")
    ]
    client_injection_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clientInjectionMessage"),
        pydantic.Field(alias="clientInjectionMessage"),
    ] = None
    client_injection_status: typing_extensions.Annotated[
        typing.Optional[StageStatus],
        FieldMetadata(alias="clientInjectionStatus"),
        pydantic.Field(alias="clientInjectionStatus"),
    ] = None
    cross_seeded: typing_extensions.Annotated[
        bool, FieldMetadata(alias="crossSeeded"), pydantic.Field(alias="crossSeeded")
    ]
    failures: typing.Optional[typing.List[WorkflowFailure]] = None
    remote_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="remoteId"), pydantic.Field(alias="remoteId")
    ] = None
    remote_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="remoteUrl"), pydantic.Field(alias="remoteUrl")
    ] = None
    status: StageStatus
    submission_status: typing_extensions.Annotated[
        typing.Optional[StageStatus], FieldMetadata(alias="submissionStatus"), pydantic.Field(alias="submissionStatus")
    ] = None
    tracker_id: typing_extensions.Annotated[
        TrackerId, FieldMetadata(alias="trackerId"), pydantic.Field(alias="trackerId")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
