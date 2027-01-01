

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .required_action_id import RequiredActionId
from .workflow_revision import WorkflowRevision


class RequiredActionAnswer(UniversalBaseModel):
    action_id: typing_extensions.Annotated[
        RequiredActionId, FieldMetadata(alias="actionId"), pydantic.Field(alias="actionId")
    ]
    confirmed: typing.Optional[bool] = None
    selected_values: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="selectedValues"), pydantic.Field(alias="selectedValues")
    ] = None
    text_value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="textValue"), pydantic.Field(alias="textValue")
    ] = None
    workflow_revision: typing_extensions.Annotated[
        WorkflowRevision, FieldMetadata(alias="workflowRevision"), pydantic.Field(alias="workflowRevision")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
