

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiCircleMembership(UniversalBaseModel):
    """
    A circle membership that the person has. A circle membership is created by adding a person to a circle by person-id or by email.
    """

    circle_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="circleId"),
        pydantic.Field(alias="circleId", description="The circle that the person belongs to."),
    ] = None
    """
    The circle that the person belongs to.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
