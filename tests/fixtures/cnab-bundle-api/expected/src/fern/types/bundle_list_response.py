

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .bundle import Bundle


class BundleListResponse(UniversalBaseModel):
    items: typing.Optional[typing.List[Bundle]] = None
    total: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total number of bundles
    """

    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of items per page
    """

    offset: typing.Optional[int] = pydantic.Field(default=None)
    """
    Current offset
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
