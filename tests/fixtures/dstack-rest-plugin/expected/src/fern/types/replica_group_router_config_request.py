

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .replica_group_router_config_request_type import ReplicaGroupRouterConfigRequestType


class ReplicaGroupRouterConfigRequest(UniversalBaseModel):
    type: typing.Optional[ReplicaGroupRouterConfigRequestType] = pydantic.Field(default=None)
    """
    The router implementation for this replica group. `sglang` runs the SGLang router and dstack syncs worker URLs to it. `dynamo` runs the NVIDIA Dynamo frontend, which discovers workers itself via etcd/NATS.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
