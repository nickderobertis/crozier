

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .execution import Execution
from .modification_info import ModificationInfo
from .tasks import Tasks
from .throttle import Throttle
from .trigger import Trigger
from .workflow_owner_type import WorkflowOwnerType


class Workflow(UniversalBaseModel):
    id: typing.Optional[str] = None
    title: str
    tasks: typing.Optional[Tasks] = None
    task_defaults: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="taskDefaults"),
        pydantic.Field(alias="taskDefaults"),
    ] = None
    last_execution: typing_extensions.Annotated[
        typing.Optional[Execution], FieldMetadata(alias="lastExecution"), pydantic.Field(alias="lastExecution")
    ] = None
    description: typing.Optional[str] = None
    version: typing.Optional[int] = None
    actor: typing.Optional[str] = None
    owner: typing.Optional[str] = None
    owner_type: typing_extensions.Annotated[
        typing.Optional[WorkflowOwnerType],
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
    trigger_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="triggerType"), pydantic.Field(alias="triggerType")
    ] = None
    schema_version: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="schemaVersion"), pydantic.Field(alias="schemaVersion")
    ] = None
    throttle: typing.Optional[Throttle] = None
    trigger: typing.Optional[Trigger] = None
    modification_info: typing_extensions.Annotated[
        typing.Optional[ModificationInfo],
        FieldMetadata(alias="modificationInfo"),
        pydantic.Field(alias="modificationInfo"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
