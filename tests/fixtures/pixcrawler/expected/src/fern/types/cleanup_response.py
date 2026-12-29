

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CleanupResponse(UniversalBaseModel):
    """
    Response model for cleanup operation.
    """

    files_deleted: int = pydantic.Field()
    """
    Number of files deleted
    """

    space_freed_bytes: int = pydantic.Field()
    """
    Space freed in bytes
    """

    space_freed_gb: float = pydantic.Field()
    """
    Space freed in GB
    """

    dry_run: bool = pydantic.Field()
    """
    Whether this was a dry run
    """

    completed_at: dt.datetime = pydantic.Field()
    """
    Completion timestamp
    """

    message: str = pydantic.Field()
    """
    Result message
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
