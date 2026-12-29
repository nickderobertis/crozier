

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .link_status import LinkStatus
from .measurement_error_code import MeasurementErrorCode
from .measurement_kind import MeasurementKind
from .phy_status import PhyStatus
from .port_config import PortConfig
from .port_counters import PortCounters
from .port_status_error_code import PortStatusErrorCode


class SpComponentDetails_PortStatus(UniversalBaseModel):
    type: typing.Literal["port_status"] = "port_status"
    cfg: PortConfig
    counters: PortCounters
    link_status: LinkStatus
    phy_status: typing.Optional[PhyStatus] = None
    port: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpComponentDetails_PortStatusError(UniversalBaseModel):
    type: typing.Literal["port_status_error"] = "port_status_error"
    code: PortStatusErrorCode
    port: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpComponentDetails_Measurement(UniversalBaseModel):
    type: typing.Literal["measurement"] = "measurement"
    kind: MeasurementKind
    name: str
    value: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpComponentDetails_MeasurementError(UniversalBaseModel):
    type: typing.Literal["measurement_error"] = "measurement_error"
    error: MeasurementErrorCode
    kind: MeasurementKind
    name: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SpComponentDetails = typing_extensions.Annotated[
    typing.Union[
        SpComponentDetails_PortStatus,
        SpComponentDetails_PortStatusError,
        SpComponentDetails_Measurement,
        SpComponentDetails_MeasurementError,
    ],
    pydantic.Field(discriminator="type"),
]
