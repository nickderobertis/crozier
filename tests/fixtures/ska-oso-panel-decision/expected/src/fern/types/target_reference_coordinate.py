

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .solar_system_object_name import SolarSystemObjectName


class TargetReferenceCoordinate_Altaz(UniversalBaseModel):
    kind: typing.Literal["altaz"] = "altaz"
    az: float
    el: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class TargetReferenceCoordinate_Galactic(UniversalBaseModel):
    kind: typing.Literal["galactic"] = "galactic"
    l: float
    b: float
    pm_l: typing.Optional[float] = None
    pm_b: typing.Optional[float] = None
    epoch: typing.Optional[float] = None
    parallax: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class TargetReferenceCoordinate_Icrs(UniversalBaseModel):
    kind: typing.Literal["icrs"] = "icrs"
    ra_str: typing.Optional[str] = None
    dec_str: typing.Optional[str] = None
    pm_ra: typing.Optional[float] = None
    pm_dec: typing.Optional[float] = None
    parallax: typing.Optional[float] = None
    epoch: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class TargetReferenceCoordinate_Special(UniversalBaseModel):
    kind: typing.Literal["special"] = "special"
    name: SolarSystemObjectName

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


TargetReferenceCoordinate = typing_extensions.Annotated[
    typing.Union[
        TargetReferenceCoordinate_Altaz,
        TargetReferenceCoordinate_Galactic,
        TargetReferenceCoordinate_Icrs,
        TargetReferenceCoordinate_Special,
    ],
    pydantic.Field(discriminator="kind"),
]
