

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_field_emergency_info_emergency_level import (
    AppsPeopleOzExternalMergedpeopleapiFieldEmergencyInfoEmergencyLevel,
)


class AppsPeopleOzExternalMergedpeopleapiFieldEmergencyInfo(UniversalBaseModel):
    """
    Emergency information for Person field, such as Phone or Email. See go/emergency-trusted-contacts-papi.
    """

    emergency_level: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiFieldEmergencyInfoEmergencyLevel],
        FieldMetadata(alias="emergencyLevel"),
        pydantic.Field(alias="emergencyLevel"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
