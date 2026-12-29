

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiCertifiedBornBefore(UniversalBaseModel):
    """
    Information related to domain administrator (or authority) certification of a users age.
    """

    born_before: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bornBefore"),
        pydantic.Field(alias="bornBefore", description="Indicates that the user was born at or before this time."),
    ] = None
    """
    Indicates that the user was born at or before this time.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
