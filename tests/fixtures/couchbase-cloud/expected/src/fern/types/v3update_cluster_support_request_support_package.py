

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .v3support_package_timezones import V3SupportPackageTimezones
from .v3support_package_type import V3SupportPackageType


class V3UpdateClusterSupportRequestSupportPackage(UniversalBaseModel):
    """
    One from "Basic", "DeveloperPro" or "Enterprise"
    """

    timezone: typing.Optional[V3SupportPackageTimezones] = None
    type: V3SupportPackageType

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
