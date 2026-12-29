

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .python_code_function_input_schema import PythonCodeFunctionInputSchema
from .python_code_function_output_schema import PythonCodeFunctionOutputSchema


class PythonCodeFunction(UniversalBaseModel):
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
