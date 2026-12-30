

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_caller_id_extended_data_caller_id_source_source_type import (
    AppsPeopleOzExternalMergedpeopleapiCallerIdExtendedDataCallerIdSourceSourceType,
)


class AppsPeopleOzExternalMergedpeopleapiCallerIdExtendedDataCallerIdSource(UniversalBaseModel):
    source_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiCallerIdExtendedDataCallerIdSourceSourceType],
        FieldMetadata(alias="sourceType"),
        pydantic.Field(alias="sourceType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
