

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .process_cooling import ProcessCooling
from .process_global_status import ProcessGlobalStatus
from .process_heating import ProcessHeating
from .process_lift import ProcessLift
from .process_program import ProcessProgram
from .process_rotation import ProcessRotation
from .process_vacuum import ProcessVacuum


class Process(UniversalBaseModel):
    """
    Current process
    """

    heating: typing.Optional[ProcessHeating] = pydantic.Field(default=None)
    """
    Heating related parameters
    """

    cooling: typing.Optional[ProcessCooling] = pydantic.Field(default=None)
    """
    Cooling related parameters
    """

    vacuum: typing.Optional[ProcessVacuum] = pydantic.Field(default=None)
    """
    Vacuum related parameters.
    """

    rotation: typing.Optional[ProcessRotation] = pydantic.Field(default=None)
    """
    Rotation related parameters
    """

    lift: typing.Optional[ProcessLift] = pydantic.Field(default=None)
    """
    Evaporating flask lift related parameters.
    """

    program: typing.Optional[ProcessProgram] = pydantic.Field(default=None)
    """
    The program currently in use.
    """

    global_status: typing_extensions.Annotated[
        typing.Optional[ProcessGlobalStatus],
        FieldMetadata(alias="globalStatus"),
        pydantic.Field(alias="globalStatus", description="Global instrument status."),
    ] = None
    """
    Global instrument status.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
