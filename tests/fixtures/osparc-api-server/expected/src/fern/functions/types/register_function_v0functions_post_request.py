

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.project_function_input_schema import ProjectFunctionInputSchema
from ...types.project_function_output_schema import ProjectFunctionOutputSchema
from ...types.python_code_function_input_schema import PythonCodeFunctionInputSchema
from ...types.python_code_function_output_schema import PythonCodeFunctionOutputSchema
from ...types.solver_function_input_schema import SolverFunctionInputSchema
from ...types.solver_function_output_schema import SolverFunctionOutputSchema


class RegisterFunctionV0FunctionsPostRequest_Project(UniversalBaseModel):
    function_class: typing.Literal["PROJECT"] = "PROJECT"
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    input_schema: ProjectFunctionInputSchema
    output_schema: ProjectFunctionOutputSchema
    default_inputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    project_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RegisterFunctionV0FunctionsPostRequest_PythonCode(UniversalBaseModel):
    function_class: typing.Literal["PYTHON_CODE"] = "PYTHON_CODE"
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    input_schema: PythonCodeFunctionInputSchema
    output_schema: PythonCodeFunctionOutputSchema
    default_inputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    code_url: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RegisterFunctionV0FunctionsPostRequest_Solver(UniversalBaseModel):
    function_class: typing.Literal["SOLVER"] = "SOLVER"
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    input_schema: SolverFunctionInputSchema
    output_schema: SolverFunctionOutputSchema
    default_inputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    solver_key: str
    solver_version: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


RegisterFunctionV0FunctionsPostRequest = typing_extensions.Annotated[
    typing.Union[
        RegisterFunctionV0FunctionsPostRequest_Project,
        RegisterFunctionV0FunctionsPostRequest_PythonCode,
        RegisterFunctionV0FunctionsPostRequest_Solver,
    ],
    pydantic.Field(discriminator="function_class"),
]
