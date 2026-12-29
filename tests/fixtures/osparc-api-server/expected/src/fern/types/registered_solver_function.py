

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .registered_solver_function_input_schema import RegisteredSolverFunctionInputSchema
from .registered_solver_function_output_schema import RegisteredSolverFunctionOutputSchema


class RegisteredSolverFunction(UniversalBaseModel):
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
