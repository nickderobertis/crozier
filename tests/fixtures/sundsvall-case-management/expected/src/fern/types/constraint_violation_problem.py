

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .throwable_problem import ThrowableProblem
from .violation import Violation


class ConstraintViolationProblem(UniversalBaseModel):
    type: typing.Optional[str] = None
    status: typing.Optional[int] = None
    violations: typing.Optional[typing.List[Violation]] = None
    title: typing.Optional[str] = None
    detail: typing.Optional[str] = None
    cause_as_problem: typing_extensions.Annotated[
        typing.Optional[ThrowableProblem], FieldMetadata(alias="causeAsProblem"), pydantic.Field(alias="causeAsProblem")
    ] = None
    instance: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
