

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .function_job_status import FunctionJobStatus


class PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero_Project(UniversalBaseModel):
    function_class: typing.Literal["PROJECT"] = "PROJECT"
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    function_uid: str
    inputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    outputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    uid: str
    created_at: dt.datetime
    status: FunctionJobStatus
    project_job_id: typing.Optional[str] = None
    job_creation_task_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero_PythonCode(UniversalBaseModel):
    function_class: typing.Literal["PYTHON_CODE"] = "PYTHON_CODE"
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    function_uid: str
    inputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    outputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    uid: str
    created_at: dt.datetime
    status: FunctionJobStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero_Solver(UniversalBaseModel):
    function_class: typing.Literal["SOLVER"] = "SOLVER"
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    function_uid: str
    inputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    outputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    uid: str
    created_at: dt.datetime
    status: FunctionJobStatus
    solver_job_id: typing.Optional[str] = None
    job_creation_task_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero = typing_extensions.Annotated[
    typing.Union[
        PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero_Project,
        PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero_PythonCode,
        PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero_Solver,
    ],
    pydantic.Field(discriminator="function_class"),
]
