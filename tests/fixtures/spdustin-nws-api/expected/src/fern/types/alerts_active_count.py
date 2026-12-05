

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AlertsActiveCount(UniversalBaseModel):
    total: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of active alerts
    """

    land: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of active alerts affecting land zones
    """

    marine: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of active alerts affecting marine zones
    """

    regions: typing.Optional[typing.Dict[str, int]] = pydantic.Field(default=None)
    """
    Active alerts by marine region
    """

    areas: typing.Optional[typing.Dict[str, int]] = pydantic.Field(default=None)
    """
    Active alerts by area (state/territory)
    """

    zones: typing.Optional[typing.Dict[str, int]] = pydantic.Field(default=None)
    """
    Active alerts by NWS public zone or county code
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
