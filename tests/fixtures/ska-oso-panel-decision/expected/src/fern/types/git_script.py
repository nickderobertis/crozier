

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .python_arguments import PythonArguments


class GitScript(UniversalBaseModel):
    """
    Represents an GitScript to be run as an activity in an SKA scheduling block.
    """

    function_args: typing.Optional[typing.Dict[str, PythonArguments]] = None
    repo: str
    path: str
    branch: typing.Optional[str] = None
    commit: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
