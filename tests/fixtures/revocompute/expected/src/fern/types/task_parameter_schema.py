

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .task_parameter_schema_schema import TaskParameterSchemaSchema
from .task_parameter_schema_type import TaskParameterSchemaType


class TaskParameterSchema(UniversalBaseModel):
    """
    Draft 2020-12 parameter schema projected without modification from the owning task.yaml
    """

    schema_: typing_extensions.Annotated[
        TaskParameterSchemaSchema, FieldMetadata(alias="$schema"), pydantic.Field(alias="$schema")
    ]
    type: TaskParameterSchemaType
    additional_properties: typing_extensions.Annotated[
        bool, FieldMetadata(alias="additionalProperties"), pydantic.Field(alias="additionalProperties")
    ]
    properties: typing.Dict[str, typing.Dict[str, typing.Any]]
    required: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
