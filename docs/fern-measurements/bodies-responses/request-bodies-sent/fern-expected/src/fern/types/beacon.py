

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .beacon_lens import BeaconLens
from .beacon_signal import BeaconSignal


class Base(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: str
    signal: BeaconSignal

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Beacon_Steady(Base):
    kind: typing.Literal["steady"] = "steady"
    lens: BeaconLens

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Beacon_Flashing(Base):
    kind: typing.Literal["flashing"] = "flashing"
    interval: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Beacon = typing_extensions.Annotated[typing.Union[Beacon_Steady, Beacon_Flashing], pydantic.Field(discriminator="kind")]
