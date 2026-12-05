

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BatchRequestCounts(UniversalBaseModel):
    """
    The request counts for different statuses within the batch.
    """

    total: int = pydantic.Field()
    """
    Total number of requests in the batch.
    """

    completed: int = pydantic.Field()
    """
    Number of requests that have been completed successfully.
    """

    failed: int = pydantic.Field()
    """
    Number of requests that have failed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
