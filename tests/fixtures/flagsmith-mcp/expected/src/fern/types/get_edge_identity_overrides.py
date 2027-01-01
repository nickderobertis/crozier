

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_edge_identity_overrides_result import GetEdgeIdentityOverridesResult


class GetEdgeIdentityOverrides(UniversalBaseModel):
    results: typing.List[GetEdgeIdentityOverridesResult]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
