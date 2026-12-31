

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .seek_pagination import SeekPagination
from .tenant import Tenant


class TenantPaginatedResult(UniversalBaseModel):
    """
    Paginated list of tenants.
    """

    models: typing.Optional[typing.List[Tenant]] = pydantic.Field(default=None)
    """
    Array of tenant objects.
    """

    pagination: typing.Optional[SeekPagination] = None
    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total count of all tenants.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
