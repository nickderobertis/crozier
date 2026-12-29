

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .angle_units import AngleUnits
from .coordinates_offset import CoordinatesOffset
from .quantity import Quantity


class PointingPatternParametersItem_CrossScanParameters(UniversalBaseModel):
    kind: typing.Literal["CrossScanParameters"] = "CrossScanParameters"
    offset_arcsec: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PointingPatternParametersItem_FivePointParameters(UniversalBaseModel):
    kind: typing.Literal["FivePointParameters"] = "FivePointParameters"
    offset_arcsec: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PointingPatternParametersItem_PointedMosaicParameters(UniversalBaseModel):
    kind: typing.Literal["PointedMosaicParameters"] = "PointedMosaicParameters"
    offsets: typing.Optional[typing.List[CoordinatesOffset]] = None
    units: AngleUnits

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PointingPatternParametersItem_RasterParameters(UniversalBaseModel):
    kind: typing.Literal["RasterParameters"] = "RasterParameters"
    row_length_arcsec: typing.Optional[float] = None
    row_offset_arcsec: typing.Optional[float] = None
    n_rows: typing.Optional[int] = None
    pa: typing.Optional[float] = None
    unidirectional: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PointingPatternParametersItem_SinglePointParameters(UniversalBaseModel):
    kind: typing.Literal["SinglePointParameters"] = "SinglePointParameters"
    offset_x_arcsec: typing.Optional[float] = None
    offset_y_arcsec: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PointingPatternParametersItem_SpiralParameters(UniversalBaseModel):
    kind: typing.Literal["SpiralParameters"] = "SpiralParameters"
    scan_extent: typing.Optional[Quantity] = None
    track_time: typing.Optional[Quantity] = None
    cycle_track_time: typing.Optional[Quantity] = None
    slow_time: typing.Optional[Quantity] = None
    sample_time: typing.Optional[Quantity] = None
    scan_speed: typing.Optional[Quantity] = None
    slew_speed: typing.Optional[Quantity] = None
    twist_factor: typing.Optional[float] = None
    high_el_slowdown_factor: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PointingPatternParametersItem_StarRasterParameters(UniversalBaseModel):
    kind: typing.Literal["StarRasterParameters"] = "StarRasterParameters"
    row_length_arcsec: typing.Optional[float] = None
    n_rows: typing.Optional[int] = None
    row_offset_angle: typing.Optional[float] = None
    unidirectional: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


PointingPatternParametersItem = typing_extensions.Annotated[
    typing.Union[
        PointingPatternParametersItem_CrossScanParameters,
        PointingPatternParametersItem_FivePointParameters,
        PointingPatternParametersItem_PointedMosaicParameters,
        PointingPatternParametersItem_RasterParameters,
        PointingPatternParametersItem_SinglePointParameters,
        PointingPatternParametersItem_SpiralParameters,
        PointingPatternParametersItem_StarRasterParameters,
    ],
    pydantic.Field(discriminator="kind"),
]
