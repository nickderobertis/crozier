

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .scep_profiles_algorithm_rsa import ScepProfilesAlgorithmRsa


class ScepProfilesAlgorithm(UniversalBaseModel):
    rsa: typing.Optional[ScepProfilesAlgorithmRsa] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
