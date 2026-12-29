

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IndexingMobileVoltCoreWebVitals(UniversalBaseModel):
    """
    Core Web Vitals (https://web.dev/vitals/) carried in VoltSignal: the field data metrics extracted from UKM aggregated 75-percentile data.
    """

    cls: typing.Optional[str] = pydantic.Field(default=None)
    """
    Cumulative Layout Shift.
    """

    fid: typing.Optional[str] = pydantic.Field(default=None)
    """
    First Input Delay.
    """

    inp: typing.Optional[str] = None
    lcp: typing.Optional[str] = pydantic.Field(default=None)
    """
    Largest Contentful Paint.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
