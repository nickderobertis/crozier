

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.endpoint_info import EndpointInfo


class ListClusterEndpointsResponse(UniversalBaseModel):
    items: typing.List[EndpointInfo] = pydantic.Field()
    """
    List of items
    """

    total_count: int = pydantic.Field()
    """
    Total number of items (before pagination)
    """

    offset: int = pydantic.Field()
    """
    Current offset
    """

    limit: int = pydantic.Field()
    """
    Current limit
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
