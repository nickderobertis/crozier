

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_about_me_extended_data_name_display_options import (
    AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataNameDisplayOptions,
)
from .apps_people_oz_external_mergedpeopleapi_about_me_extended_data_photos_compare_data import (
    AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataPhotosCompareData,
)
from .apps_people_oz_external_mergedpeopleapi_about_me_extended_data_profile_editability import (
    AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataProfileEditability,
)
from .apps_people_oz_external_mergedpeopleapi_about_me_extended_data_profile_name_modification_history import (
    AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataProfileNameModificationHistory,
)


class AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedData(UniversalBaseModel):
    """
    Extension data for use in AboutMe.
    """

    name_display_options: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataNameDisplayOptions],
        FieldMetadata(alias="nameDisplayOptions"),
        pydantic.Field(alias="nameDisplayOptions"),
    ] = None
    photos_compare_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataPhotosCompareData],
        FieldMetadata(alias="photosCompareData"),
        pydantic.Field(alias="photosCompareData"),
    ] = None
    profile_editability: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataProfileEditability],
        FieldMetadata(alias="profileEditability"),
        pydantic.Field(alias="profileEditability"),
    ] = None
    profile_name_modification_history: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataProfileNameModificationHistory],
        FieldMetadata(alias="profileNameModificationHistory"),
        pydantic.Field(alias="profileNameModificationHistory"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
