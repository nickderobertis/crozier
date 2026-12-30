

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bath_info import BathInfo
from .chiller_info import ChillerInfo
from .controller_info import ControllerInfo
from .pump_info import PumpInfo
from .rotavapor_info import RotavaporInfo
from .vacubox_info import VacuboxInfo


class Info(UniversalBaseModel):
    """
    Device information.
    """

    system_class: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="systemClass"),
        pydantic.Field(alias="systemClass", description="Type of device, e.g. Rotavapor, Lyovapor, etc."),
    ] = None
    """
    Type of device, e.g. Rotavapor, Lyovapor, etc.
    """

    system_line: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="systemLine"),
        pydantic.Field(alias="systemLine", description="System line, e.g. R-100, R-300, etc."),
    ] = None
    """
    System line, e.g. R-100, R-300, etc.
    """

    system_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="systemName"),
        pydantic.Field(alias="systemName", description="User configurable system name."),
    ] = None
    """
    User configurable system name.
    """

    controller: ControllerInfo
    bath: typing.Optional[BathInfo] = None
    chiller: typing.Optional[ChillerInfo] = None
    rotavapor: typing.Optional[RotavaporInfo] = None
    pump: typing.Optional[PumpInfo] = None
    vacubox: typing.Optional[VacuboxInfo] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
