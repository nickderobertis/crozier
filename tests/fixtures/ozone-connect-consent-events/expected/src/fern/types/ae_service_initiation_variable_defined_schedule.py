

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_service_initiation_variable_schedule import AeServiceInitiationVariableSchedule


class AeServiceInitiationVariableDefinedSchedule(UniversalBaseModel):
    """
    Payment Schedule denoting a list of pre-defined future dated payments all with variable amounts and dates.
    """

    schedule: typing_extensions.Annotated[
        typing.List[AeServiceInitiationVariableSchedule],
        FieldMetadata(alias="Schedule"),
        pydantic.Field(alias="Schedule"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
