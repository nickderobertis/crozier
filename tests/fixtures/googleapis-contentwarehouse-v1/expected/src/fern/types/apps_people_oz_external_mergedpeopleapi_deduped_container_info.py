

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_deduped_container_info_container_type import (
    AppsPeopleOzExternalMergedpeopleapiDedupedContainerInfoContainerType,
)


class AppsPeopleOzExternalMergedpeopleapiDedupedContainerInfo(UniversalBaseModel):
    """
    Container information for deduping. When two fields have the same value and only differ by field.metadata a service implementation can choose to avoid duplicating the fields and instead set field.metadata.other_deduped_containers This type can include information on the dedupe type (for example, strict value match vs. lenient value match)
    """

    container_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiDedupedContainerInfoContainerType],
        FieldMetadata(alias="containerType"),
        pydantic.Field(alias="containerType", description="See SourceIdentity.container_type"),
    ] = None
    """
    See SourceIdentity.container_type
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    See SourceIdentity.id
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
