

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sp_ignition_system_type import SpIgnitionSystemType


class SpIgnitionYes(UniversalBaseModel):
    ctrl_detect0: typing_extensions.Annotated[
        bool, FieldMetadata(alias="ctrl_detect_0"), pydantic.Field(alias="ctrl_detect_0")
    ]
    ctrl_detect1: typing_extensions.Annotated[
        bool, FieldMetadata(alias="ctrl_detect_1"), pydantic.Field(alias="ctrl_detect_1")
    ]
    flt_a2: bool = pydantic.Field()
    """
    Fault from the A2 power domain
    """

    flt_a3: bool = pydantic.Field()
    """
    Fault from the A3 power domain
    """

    flt_rot: bool = pydantic.Field()
    """
    Fault from the RoT
    """

    flt_sp: bool = pydantic.Field()
    """
    Fault from the SP
    """

    id: SpIgnitionSystemType
    power: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
