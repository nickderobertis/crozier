

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ModelEndpointDeploymentState(UniversalBaseModel):
    """
    This is the entity-layer class for the deployment settings related to a Model Endpoint.
    """

    min_workers: int
    max_workers: int
    per_worker: int
    concurrent_requests_per_worker: int
    forwarder_max_concurrency: typing.Optional[int] = None
    available_workers: typing.Optional[int] = None
    unavailable_workers: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
