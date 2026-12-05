

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VectorStoreObjectFileCounts(UniversalBaseModel):
    in_progress: int = pydantic.Field()
    """
    The number of files that are currently being processed.
    """

    completed: int = pydantic.Field()
    """
    The number of files that have been successfully processed.
    """

    failed: int = pydantic.Field()
    """
    The number of files that have failed to process.
    """

    cancelled: int = pydantic.Field()
    """
    The number of files that were cancelled.
    """

    total: int = pydantic.Field()
    """
    The total number of files.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
