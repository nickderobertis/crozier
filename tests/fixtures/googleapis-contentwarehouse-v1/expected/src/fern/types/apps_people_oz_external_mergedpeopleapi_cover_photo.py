

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiCoverPhoto(UniversalBaseModel):
    """
    CoverPhoto is the long banner photo (also called full bleed photo) at the top of G+ profile page.
    """

    image_height: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="imageHeight"), pydantic.Field(alias="imageHeight")
    ] = None
    image_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="imageId"), pydantic.Field(alias="imageId")
    ] = None
    image_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="imageUrl"), pydantic.Field(alias="imageUrl")
    ] = None
    image_width: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="imageWidth"), pydantic.Field(alias="imageWidth")
    ] = None
    is_animated: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isAnimated"), pydantic.Field(alias="isAnimated")
    ] = None
    is_default: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isDefault"), pydantic.Field(alias="isDefault")
    ] = None
    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
