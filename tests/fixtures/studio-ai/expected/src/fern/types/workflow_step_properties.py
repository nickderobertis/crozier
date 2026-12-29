

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workflow_step_properties_agent_id import WorkflowStepPropertiesAgentId
from .workflow_step_properties_deps import WorkflowStepPropertiesDeps
from .workflow_step_properties_id import WorkflowStepPropertiesId
from .workflow_step_properties_role import WorkflowStepPropertiesRole
from .workflow_step_properties_task import WorkflowStepPropertiesTask


class WorkflowStepProperties(UniversalBaseModel):
    id: typing.Optional[WorkflowStepPropertiesId] = None
    task: typing.Optional[WorkflowStepPropertiesTask] = None
    role: typing.Optional[WorkflowStepPropertiesRole] = None
    agent_id: typing_extensions.Annotated[
        typing.Optional[WorkflowStepPropertiesAgentId], FieldMetadata(alias="agentId"), pydantic.Field(alias="agentId")
    ] = None
    deps: typing.Optional[WorkflowStepPropertiesDeps] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
