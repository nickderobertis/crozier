

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .plugin_method_response_dto_schema import PluginMethodResponseDtoSchema
from .workflow_type import WorkflowType


class PluginMethodResponseDto(UniversalBaseModel):
    description: str = pydantic.Field()
    """
    Description
    """

    host_functions: typing_extensions.Annotated[
        bool, FieldMetadata(alias="hostFunctions"), pydantic.Field(alias="hostFunctions")
    ]
    key: str = pydantic.Field()
    """
    Key
    """

    name: str = pydantic.Field()
    """
    Name
    """

    schema_: typing_extensions.Annotated[
        typing.Optional[PluginMethodResponseDtoSchema], FieldMetadata(alias="schema"), pydantic.Field(alias="schema")
    ] = None
    title: str = pydantic.Field()
    """
    Title
    """

    types: typing.List[WorkflowType] = pydantic.Field()
    """
    Workflow types
    """

    ui_hints: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="uiHints"), pydantic.Field(alias="uiHints", description="Ui hints")
    ]
    """
    Ui hints
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
