

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .support_package_type import SupportPackageType
from .support_timezones import SupportTimezones


class CreateClusterRequestSupportPackage(UniversalBaseModel):
    """
    if support package is not set then default support package is used.
    """

    type: SupportPackageType
    timezone: SupportTimezones

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
