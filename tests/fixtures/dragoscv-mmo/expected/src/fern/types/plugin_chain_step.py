

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .plugin_chain_step_params_value import PluginChainStepParamsValue


class PluginChainStep(UniversalBaseModel):
    path: str = pydantic.Field()
    """
    Must already be in the cached inventory.
    """

    params: typing.Optional[typing.Dict[str, PluginChainStepParamsValue]] = None
    bypass: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
