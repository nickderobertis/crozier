

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .outcome import Outcome


class CodeExecutionResult(UniversalBaseModel):
    """
    Result of executing the ExecutableCode.

    Generated only when the `CodeExecution` tool is used.
    """

    outcome: typing.Optional[Outcome] = pydantic.Field(default=None)
    """
    Required. Outcome of the code execution.
    """

    output: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Contains stdout when code execution is successful, stderr or other description otherwise.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. The identifier of the `ExecutableCode` part this result is for. Only populated if the corresponding `ExecutableCode` has an id. This field is not supported in Vertex AI.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
