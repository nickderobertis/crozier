

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .registered_python_code_function_input_schema import RegisteredPythonCodeFunctionInputSchema
from .registered_python_code_function_output_schema import RegisteredPythonCodeFunctionOutputSchema


class RegisteredPythonCodeFunction(UniversalBaseModel):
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
