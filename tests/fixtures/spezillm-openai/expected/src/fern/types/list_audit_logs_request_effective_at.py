

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ListAuditLogsRequestEffectiveAt(UniversalBaseModel):
    gt: typing.Optional[int] = pydantic.Field(default=None)
    """
    Return only events whose `effective_at` (Unix seconds) is greater than this value.
    """

    gte: typing.Optional[int] = pydantic.Field(default=None)
    """
    Return only events whose `effective_at` (Unix seconds) is greater than or equal to this value.
    """

    lt: typing.Optional[int] = pydantic.Field(default=None)
    """
    Return only events whose `effective_at` (Unix seconds) is less than this value.
    """

    lte: typing.Optional[int] = pydantic.Field(default=None)
    """
    Return only events whose `effective_at` (Unix seconds) is less than or equal to this value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
