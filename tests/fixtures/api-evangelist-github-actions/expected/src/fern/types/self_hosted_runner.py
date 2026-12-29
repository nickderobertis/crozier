

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .runner_label import RunnerLabel


class SelfHostedRunner(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The id of the runner.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the runner.
    """

    os: typing.Optional[str] = pydantic.Field(default=None)
    """
    The operating system of the runner.
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    The status of the runner.
    """

    busy: typing.Optional[bool] = None
    labels: typing.Optional[typing.List[RunnerLabel]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
