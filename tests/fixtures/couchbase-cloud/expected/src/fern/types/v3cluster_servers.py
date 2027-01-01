

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .v3cluster_storage import V3ClusterStorage


class V3ClusterServers(UniversalBaseModel):
    size: int
    compute: str = pydantic.Field()
    """
    Compute instance type
    """

    services: typing.List[str]
    storage: V3ClusterStorage

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
