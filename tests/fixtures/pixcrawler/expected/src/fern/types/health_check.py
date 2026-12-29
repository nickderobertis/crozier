

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HealthCheck(UniversalBaseModel):
    """
    Health check response schema.

    Provides information about the service health status
    and basic service metadata.

    Attributes:
        status: Service status indicator
        timestamp: Check timestamp
        version: API version
        environment: Environment name
    """

    status: str = pydantic.Field()
    """
    Service status indicator
    """

    timestamp: dt.datetime = pydantic.Field()
    """
    Check timestamp
    """

    version: str = pydantic.Field()
    """
    API version
    """

    environment: str = pydantic.Field()
    """
    Environment name
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
