

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .compose_app_validation_errors_ports_in_use_ports_in_use import ComposeAppValidationErrorsPortsInUsePortsInUse


class ComposeAppValidationErrorsPortsInUse(UniversalBaseModel):
    """
    This is one of the `ComposeAppValidationErrors` that can be included in the response body of compose app installation.
    """

    ports_in_use: typing.Optional[ComposeAppValidationErrorsPortsInUsePortsInUse] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
