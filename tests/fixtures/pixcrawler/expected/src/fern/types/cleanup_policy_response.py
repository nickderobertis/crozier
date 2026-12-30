

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cleanup_target import CleanupTarget


class CleanupPolicyResponse(UniversalBaseModel):
    """
    Response schema for cleanup policy.
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Creation timestamp
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    Last update timestamp
    """

    name: str = pydantic.Field()
    """
    Policy name
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Policy description
    """

    is_active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether policy is active
    """

    days_until_cleanup: int = pydantic.Field()
    """
    Days since creation/completion before cleanup
    """

    cleanup_target: typing.Optional[CleanupTarget] = pydantic.Field(default=None)
    """
    What to cleanup
    """

    filter_criteria: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Criteria to filter datasets
    """

    id: int = pydantic.Field()
    """
    Policy ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
