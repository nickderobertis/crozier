

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .experiment_environment_status import ExperimentEnvironmentStatus


class ExperimentEnvironment(UniversalBaseModel):
    status: ExperimentEnvironmentStatus = pydantic.Field()
    """
    The Experiment's status in different Environments based on the environment key.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
