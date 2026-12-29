

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workflow_run_usage_billable_macos import WorkflowRunUsageBillableMacos
from .workflow_run_usage_billable_ubuntu import WorkflowRunUsageBillableUbuntu
from .workflow_run_usage_billable_windows import WorkflowRunUsageBillableWindows


class WorkflowRunUsageBillable(UniversalBaseModel):
    ubuntu: typing_extensions.Annotated[
        typing.Optional[WorkflowRunUsageBillableUbuntu], FieldMetadata(alias="UBUNTU"), pydantic.Field(alias="UBUNTU")
    ] = None
    macos: typing_extensions.Annotated[
        typing.Optional[WorkflowRunUsageBillableMacos], FieldMetadata(alias="MACOS"), pydantic.Field(alias="MACOS")
    ] = None
    windows: typing_extensions.Annotated[
        typing.Optional[WorkflowRunUsageBillableWindows],
        FieldMetadata(alias="WINDOWS"),
        pydantic.Field(alias="WINDOWS"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
