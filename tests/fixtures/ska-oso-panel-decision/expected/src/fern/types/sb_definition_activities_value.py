

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .python_arguments import PythonArguments


class SbDefinitionActivitiesValue_Filesystem(UniversalBaseModel):
    kind: typing.Literal["filesystem"] = "filesystem"
    function_args: typing.Optional[typing.Dict[str, PythonArguments]] = None
    path: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SbDefinitionActivitiesValue_Git(UniversalBaseModel):
    kind: typing.Literal["git"] = "git"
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


class SbDefinitionActivitiesValue_Inline(UniversalBaseModel):
    kind: typing.Literal["inline"] = "inline"
    function_args: typing.Optional[typing.Dict[str, PythonArguments]] = None
    content: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SbDefinitionActivitiesValue = typing_extensions.Annotated[
    typing.Union[
        SbDefinitionActivitiesValue_Filesystem, SbDefinitionActivitiesValue_Git, SbDefinitionActivitiesValue_Inline
    ],
    pydantic.Field(discriminator="kind"),
]
