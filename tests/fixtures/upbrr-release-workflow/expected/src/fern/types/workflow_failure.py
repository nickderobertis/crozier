

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .operation_failure import OperationFailure
from .tracker_id import TrackerId


class WorkflowFailure(UniversalBaseModel):
    failure: OperationFailure
    resource: typing.Optional[str] = None
    tracker_id: typing_extensions.Annotated[
        typing.Optional[TrackerId], FieldMetadata(alias="trackerId"), pydantic.Field(alias="trackerId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
