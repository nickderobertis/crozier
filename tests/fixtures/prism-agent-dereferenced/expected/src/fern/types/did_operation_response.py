

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .did_operation_submission import DidOperationSubmission


class DidOperationResponse(UniversalBaseModel):
    scheduled_operation: typing_extensions.Annotated[
        DidOperationSubmission, FieldMetadata(alias="scheduledOperation"), pydantic.Field(alias="scheduledOperation")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
