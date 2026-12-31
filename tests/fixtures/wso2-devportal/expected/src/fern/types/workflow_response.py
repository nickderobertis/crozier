

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workflow_response_workflow_status import WorkflowResponseWorkflowStatus


class WorkflowResponse(UniversalBaseModel):
    workflow_status: typing_extensions.Annotated[
        WorkflowResponseWorkflowStatus,
        FieldMetadata(alias="workflowStatus"),
        pydantic.Field(
            alias="workflowStatus",
            description="This attribute declares whether this workflow task is approved or rejected.",
        ),
    ]
    """
    This attribute declares whether this workflow task is approved or rejected.
    """

    json_payload: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jsonPayload"),
        pydantic.Field(alias="jsonPayload", description="Attributes that returned after the workflow execution"),
    ] = None
    """
    Attributes that returned after the workflow execution
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
