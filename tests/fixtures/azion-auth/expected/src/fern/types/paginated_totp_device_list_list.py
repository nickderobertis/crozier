

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .totp_device_list import TotpDeviceList


class PaginatedTotpDeviceListList(UniversalBaseModel):
    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total number of items
    """

    total_pages: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total number of pages
    """

    page: typing.Optional[int] = pydantic.Field(default=None)
    """
    Current page number
    """

    page_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of items per page
    """

    results: typing.Optional[typing.List[TotpDeviceList]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
