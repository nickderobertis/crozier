

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HealthCheckResponse(UniversalBaseModel):
    """
    Health check response model.
    """

    database: str = pydantic.Field()
    """
    Database status
    """

    models: str = pydantic.Field()
    """
    ML models status
    """

    status: str = pydantic.Field()
    """
    Service status
    """

    storage: str = pydantic.Field()
    """
    File storage status
    """

    timestamp: str = pydantic.Field()
    """
    Check timestamp
    """

    version: str = pydantic.Field()
    """
    Application version
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
