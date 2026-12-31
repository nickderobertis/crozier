

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .couchbase_services import CouchbaseServices
from .server_aws import ServerAws
from .server_azure import ServerAzure


class Server(UniversalBaseModel):
    size: int
    services: typing.List[CouchbaseServices]
    aws: typing.Optional[ServerAws] = None
    azure: typing.Optional[ServerAzure] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
