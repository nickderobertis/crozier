

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .v3couchbase_services import V3CouchbaseServices
from .v3servers_storage import V3ServersStorage


class V3Servers(UniversalBaseModel):
    size: int = pydantic.Field()
    """
    How many nodes, value >= 3, <= 27. Total nodes in the cluster <= 27
    """

    compute: str = pydantic.Field()
    """
    Compute instance type
    """

    services: typing.List[V3CouchbaseServices] = pydantic.Field()
    """
    Array of couchbase services to be installed on the nodes
    """

    storage: V3ServersStorage

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
