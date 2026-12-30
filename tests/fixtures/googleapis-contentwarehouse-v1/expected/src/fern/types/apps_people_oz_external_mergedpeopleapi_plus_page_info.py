

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .apps_people_oz_external_mergedpeopleapi_plus_page_info_entity_type import (
    AppsPeopleOzExternalMergedpeopleapiPlusPageInfoEntityType,
)


class AppsPeopleOzExternalMergedpeopleapiPlusPageInfo(UniversalBaseModel):
    """
    Information about a plus page and the entity it represents.
    """

    application_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="applicationId"),
        pydantic.Field(
            alias="applicationId",
            description="Int64 ID of packaging-service entry; if set, the plus page is associated with a third-party application.",
        ),
    ] = None
    """
    Int64 ID of packaging-service entry; if set, the plus page is associated with a third-party application.
    """

    entity_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPlusPageInfoEntityType],
        FieldMetadata(alias="entityType"),
        pydantic.Field(alias="entityType"),
    ] = None
    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
