

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.registered_project_function_input_schema import RegisteredProjectFunctionInputSchema
from ...types.registered_project_function_output_schema import RegisteredProjectFunctionOutputSchema
from ...types.registered_python_code_function_input_schema import RegisteredPythonCodeFunctionInputSchema
from ...types.registered_python_code_function_output_schema import RegisteredPythonCodeFunctionOutputSchema
from ...types.registered_solver_function_input_schema import RegisteredSolverFunctionInputSchema
from ...types.registered_solver_function_output_schema import RegisteredSolverFunctionOutputSchema


class UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_Project(UniversalBaseModel):
    function_class: typing.Literal["PROJECT"] = "PROJECT"
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    input_schema: RegisteredProjectFunctionInputSchema
    output_schema: RegisteredProjectFunctionOutputSchema
    default_inputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    uid: str
    created_at: dt.datetime
    modified_at: dt.datetime
    project_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_PythonCode(UniversalBaseModel):
    function_class: typing.Literal["PYTHON_CODE"] = "PYTHON_CODE"
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    input_schema: RegisteredPythonCodeFunctionInputSchema
    output_schema: RegisteredPythonCodeFunctionOutputSchema
    default_inputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    uid: str
    created_at: dt.datetime
    modified_at: dt.datetime
    code_url: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_Solver(UniversalBaseModel):
    function_class: typing.Literal["SOLVER"] = "SOLVER"
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    input_schema: RegisteredSolverFunctionInputSchema
    output_schema: RegisteredSolverFunctionOutputSchema
    default_inputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    uid: str
    created_at: dt.datetime
    modified_at: dt.datetime
    solver_key: str
    solver_version: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse = typing_extensions.Annotated[
    typing.Union[
        UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_Project,
        UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_PythonCode,
        UpdateFunctionDescriptionV0FunctionsFunctionIdDescriptionPatchResponse_Solver,
    ],
    pydantic.Field(discriminator="function_class"),
]
