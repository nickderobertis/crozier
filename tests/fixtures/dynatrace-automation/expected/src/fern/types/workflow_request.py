

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tasks import Tasks
from .throttle_request import ThrottleRequest
from .trigger_request import TriggerRequest
from .workflow_request_owner_type import WorkflowRequestOwnerType


class WorkflowRequest(UniversalBaseModel):
    id: typing.Optional[str] = None
    title: str
    tasks: typing.Optional[Tasks] = None
    task_defaults: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="taskDefaults"),
        pydantic.Field(alias="taskDefaults"),
    ] = None
    description: typing.Optional[str] = None
    actor: typing.Optional[str] = None
    owner: typing.Optional[str] = None
    owner_type: typing_extensions.Annotated[
        typing.Optional[WorkflowRequestOwnerType],
        FieldMetadata(alias="ownerType"),
        pydantic.Field(alias="ownerType", description="* `USER` - USER\n* `GROUP` - GROUP"),
    ] = None
    """
    * `USER` - USER
    * `GROUP` - GROUP
    """

    is_private: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isPrivate"), pydantic.Field(alias="isPrivate")
    ] = None
    schema_version: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="schemaVersion"), pydantic.Field(alias="schemaVersion")
    ] = None
    throttle: typing.Optional[ThrottleRequest] = None
    trigger: typing.Optional[TriggerRequest] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
