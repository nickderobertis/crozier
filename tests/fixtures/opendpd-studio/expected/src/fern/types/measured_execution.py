

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .measured_execution_label import MeasuredExecutionLabel


class MeasuredExecution(UniversalBaseModel):
    """
    The C reference's speed on the machine that built the package: a property of that build, not of a deployment.
    """

    label: typing.Optional[MeasuredExecutionLabel] = None
    machine: typing.Optional[typing.Dict[str, str]] = None
    samples_per_second: float
    what: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
