

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_attribute_attribute_key import (
    AppsPeopleOzExternalMergedpeopleapiPersonAttributeAttributeKey,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiPersonAttribute(UniversalBaseModel):
    """
    Client-specific binary blob stored with Person data. This differs from ClientData, which stores structured, key-value pairs.
    """

    attribute_key: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonAttributeAttributeKey],
        FieldMetadata(alias="attributeKey"),
        pydantic.Field(alias="attributeKey"),
    ] = None
    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
