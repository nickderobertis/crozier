

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem_Project(
    UniversalBaseModel
):
    function_class: typing.Literal["PROJECT"] = "PROJECT"
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    function_uid: str
    inputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    outputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    uid: str
    created_at: dt.datetime
    project_job_id: typing.Optional[str] = None
    job_creation_task_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem_PythonCode(
    UniversalBaseModel
):
    function_class: typing.Literal["PYTHON_CODE"] = "PYTHON_CODE"
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    function_uid: str
    inputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    outputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    uid: str
    created_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem_Solver(
    UniversalBaseModel
):
    function_class: typing.Literal["SOLVER"] = "SOLVER"
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    function_uid: str
    inputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    outputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    uid: str
    created_at: dt.datetime
    solver_job_id: typing.Optional[str] = None
    job_creation_task_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem = typing_extensions.Annotated[
    typing.Union[
        FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem_Project,
        FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem_PythonCode,
        FunctionJobCollectionListFunctionJobsListV0FunctionJobCollectionsFunctionJobCollectionIdFunctionJobsListGetResponseItem_Solver,
    ],
    pydantic.Field(discriminator="function_class"),
]
