

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sp_ignition_system_type import SpIgnitionSystemType


class SpIgnition_No(UniversalBaseModel):
    """
    State of an ignition target.
    """

    present: typing.Literal["no"] = "no"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpIgnition_Yes(UniversalBaseModel):
    """
    State of an ignition target.
    """

    present: typing.Literal["yes"] = "yes"
    ctrl_detect0: typing_extensions.Annotated[
        bool, FieldMetadata(alias="ctrl_detect_0"), pydantic.Field(alias="ctrl_detect_0")
    ]
    ctrl_detect1: typing_extensions.Annotated[
        bool, FieldMetadata(alias="ctrl_detect_1"), pydantic.Field(alias="ctrl_detect_1")
    ]
    flt_a2: bool
    flt_a3: bool
    flt_rot: bool
    flt_sp: bool
    id: SpIgnitionSystemType
    power: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SpIgnition = typing_extensions.Annotated[
    typing.Union[SpIgnition_No, SpIgnition_Yes], pydantic.Field(discriminator="present")
]
