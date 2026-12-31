

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .attempt import Attempt
from .seek_pagination import SeekPagination


class AttemptPaginatedResult(UniversalBaseModel):
    """
    Paginated list of attempts.
    """

    pagination: typing.Optional[SeekPagination] = None
    models: typing.Optional[typing.List[Attempt]] = pydantic.Field(default=None)
    """
    Array of attempt objects.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
