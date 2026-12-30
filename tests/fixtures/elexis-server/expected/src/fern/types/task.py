

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .owner_task_notification import OwnerTaskNotification
from .task_trigger_type import TaskTriggerType


class Task(UniversalBaseModel):
    id: typing.Optional[str] = None
    reference_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="referenceId"), pydantic.Field(alias="referenceId")
    ] = None
    runnable_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="runnableId"),
        pydantic.Field(alias="runnableId", description="The runnable to execute."),
    ]
    """
    The runnable to execute.
    """

    trigger_type: typing_extensions.Annotated[
        TaskTriggerType, FieldMetadata(alias="triggerType"), pydantic.Field(alias="triggerType")
    ]
    trigger_parameters: typing_extensions.Annotated[
        typing.Dict[str, str], FieldMetadata(alias="triggerParameters"), pydantic.Field(alias="triggerParameters")
    ]
    owner_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="ownerId"),
        pydantic.Field(
            alias="ownerId",
            description="The owner of the task, determines the tasks rights. Only an <code>ict-administrator</code> can set a task with a non-self owner.",
        ),
    ]
    """
    The owner of the task, determines the tasks rights. Only an <code>ict-administrator</code> can set a task with a non-self owner.
    """

    runner: str = pydantic.Field()
    """
    The runner responsible for executing this task. Defaults to <code>myelexis-server</code> leaving it empty will execute it on any instance.
    """

    run_context: typing_extensions.Annotated[
        typing.Dict[str, str], FieldMetadata(alias="runContext"), pydantic.Field(alias="runContext")
    ]
    notification_type: typing_extensions.Annotated[
        OwnerTaskNotification, FieldMetadata(alias="notificationType"), pydantic.Field(alias="notificationType")
    ]
    singleton: typing.Optional[bool] = None
    system: typing.Optional[bool] = None
    active: typing.Optional[bool] = None
    incurred: typing.Optional[bool] = None
    execution_info: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="executionInfo"), pydantic.Field(alias="executionInfo")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
