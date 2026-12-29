

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .experiment_environment_update_status import ExperimentEnvironmentUpdateStatus


class ExperimentEnvironmentUpdate(UniversalBaseModel):
    status: ExperimentEnvironmentUpdateStatus = pydantic.Field()
    """
    Update the Experiment's status in different Environments based on the environment key.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
