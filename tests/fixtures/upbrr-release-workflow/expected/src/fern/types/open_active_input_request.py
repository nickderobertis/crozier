

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .continue_release_workflow_request import ContinueReleaseWorkflowRequest


class OpenActiveInputRequest(UniversalBaseModel):
    expected_revision: typing_extensions.Annotated[
        int, FieldMetadata(alias="expectedRevision"), pydantic.Field(alias="expectedRevision")
    ]
    request: ContinueReleaseWorkflowRequest

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
