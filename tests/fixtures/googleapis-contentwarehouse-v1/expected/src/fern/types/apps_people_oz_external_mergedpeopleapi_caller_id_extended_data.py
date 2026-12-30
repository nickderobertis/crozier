

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_caller_id_extended_data_caller_id_source import (
    AppsPeopleOzExternalMergedpeopleapiCallerIdExtendedDataCallerIdSource,
)


class AppsPeopleOzExternalMergedpeopleapiCallerIdExtendedData(UniversalBaseModel):
    caller_id_source: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiCallerIdExtendedDataCallerIdSource],
        FieldMetadata(alias="callerIdSource"),
        pydantic.Field(
            alias="callerIdSource", description="Indicates which data source was used to populate the caller ID result"
        ),
    ] = None
    """
    Indicates which data source was used to populate the caller ID result
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
