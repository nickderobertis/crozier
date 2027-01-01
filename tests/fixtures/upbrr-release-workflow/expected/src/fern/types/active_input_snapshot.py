

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .active_input_state import ActiveInputState
from .release_workflow_current import ReleaseWorkflowCurrent
from .workflow_id import WorkflowId


class ActiveInputSnapshot(UniversalBaseModel):
    current: typing.Optional[ReleaseWorkflowCurrent] = None
    input_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="inputId"), pydantic.Field(alias="inputId")
    ] = None
    recovery_workflow_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[WorkflowId]],
        FieldMetadata(alias="recoveryWorkflowIds"),
        pydantic.Field(alias="recoveryWorkflowIds"),
    ] = None
    revision: int
    source_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceVersion"), pydantic.Field(alias="sourceVersion")
    ] = None
    state: ActiveInputState

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
