

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .behavior import Behavior


class FunctionDeclaration(UniversalBaseModel):
    """
    Structured representation of a function declaration as defined by the [OpenAPI 3.0 specification](https://spec.openapis.org/oas/v3.0.3).

    Included in this declaration are the function name, description, parameters
    and response type. This FunctionDeclaration is a representation of a block of
    code that can be used as a `Tool` by the model and executed by the client.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Description and purpose of the function. Model uses it to decide how and whether to call the function.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required. The name of the function to call. Must start with a letter or an underscore. Must be a-z, A-Z, 0-9, or contain underscores, dots, colons and dashes, with a maximum length of 128.
    """

    parameters: typing.Optional["Schema"] = pydantic.Field(default=None)
    """
    Optional. Describes the parameters to this function in JSON Schema Object format. Reflects the Open API 3.03 Parameter Object. string Key: the name of the parameter. Parameter names are case sensitive. Schema Value: the Schema defining the type used for the parameter. For function with no parameters, this can be left unset. Parameter names must start with a letter or an underscore and must only contain chars a-z, A-Z, 0-9, or underscores with a maximum length of 64. Example with 1 required and 1 optional parameter: type: OBJECT properties: param1: type: STRING param2: type: INTEGER required: - param1
    """

    parameters_json_schema: typing_extensions.Annotated[
        typing.Optional[typing.Any],
        FieldMetadata(alias="parametersJsonSchema"),
        pydantic.Field(
            alias="parametersJsonSchema",
            description='Optional. Describes the parameters to the function in JSON Schema format. The schema must describe an object where the properties are the parameters to the function. For example: ``` { "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] } ``` This field is mutually exclusive with `parameters`.',
        ),
    ] = None
    """
    Optional. Describes the parameters to the function in JSON Schema format. The schema must describe an object where the properties are the parameters to the function. For example: ``` { "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] } ``` This field is mutually exclusive with `parameters`.
    """

    response: typing.Optional["Schema"] = pydantic.Field(default=None)
    """
    Optional. Describes the output from this function in JSON Schema format. Reflects the Open API 3.03 Response Object. The Schema defines the type used for the response value of the function.
    """

    response_json_schema: typing_extensions.Annotated[
        typing.Optional[typing.Any],
        FieldMetadata(alias="responseJsonSchema"),
        pydantic.Field(
            alias="responseJsonSchema",
            description="Optional. Describes the output from this function in JSON Schema format. The value specified by the schema is the response value of the function. This field is mutually exclusive with `response`.",
        ),
    ] = None
    """
    Optional. Describes the output from this function in JSON Schema format. The value specified by the schema is the response value of the function. This field is mutually exclusive with `response`.
    """

    behavior: typing.Optional[Behavior] = pydantic.Field(default=None)
    """
    Optional. Specifies the function Behavior. If not specified, the system keeps the current function call behavior. This field is currently only supported by the BidiGenerateContent method.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .schema import Schema

update_forward_refs(FunctionDeclaration, Schema=Schema)
