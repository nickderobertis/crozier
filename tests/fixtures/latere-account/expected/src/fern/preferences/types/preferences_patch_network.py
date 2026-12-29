

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .preferences_patch_network_mode import PreferencesPatchNetworkMode


class PreferencesPatchNetwork(UniversalBaseModel):
    mode: typing.Optional[PreferencesPatchNetworkMode] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
