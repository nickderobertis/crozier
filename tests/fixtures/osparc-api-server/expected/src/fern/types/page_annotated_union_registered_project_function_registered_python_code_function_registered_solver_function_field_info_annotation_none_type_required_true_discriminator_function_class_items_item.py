

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .registered_project_function_input_schema import RegisteredProjectFunctionInputSchema
from .registered_project_function_output_schema import RegisteredProjectFunctionOutputSchema
from .registered_python_code_function_input_schema import RegisteredPythonCodeFunctionInputSchema
from .registered_python_code_function_output_schema import RegisteredPythonCodeFunctionOutputSchema
from .registered_solver_function_input_schema import RegisteredSolverFunctionInputSchema
from .registered_solver_function_output_schema import RegisteredSolverFunctionOutputSchema


class PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Project(
    UniversalBaseModel
):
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


class PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_PythonCode(
    UniversalBaseModel
):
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


class PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Solver(
    UniversalBaseModel
):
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


PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem = typing_extensions.Annotated[
    typing.Union[
        PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Project,
        PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_PythonCode,
        PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Solver,
    ],
    pydantic.Field(discriminator="function_class"),
]
