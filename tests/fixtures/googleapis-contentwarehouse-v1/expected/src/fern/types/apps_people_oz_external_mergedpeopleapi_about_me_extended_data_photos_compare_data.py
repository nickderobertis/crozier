

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_about_me_extended_data_photos_compare_data_diff_data import (
    AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataPhotosCompareDataDiffData,
)


class AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataPhotosCompareData(UniversalBaseModel):
    diff_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataPhotosCompareDataDiffData],
        FieldMetadata(alias="diffData"),
        pydantic.Field(alias="diffData"),
    ] = None
    high_res_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="highResUrl"), pydantic.Field(alias="highResUrl")
    ] = None
    inconsistent_photo: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inconsistentPhoto"),
        pydantic.Field(
            alias="inconsistentPhoto",
            description="True if photo diff is greater than 0.01 on any color band, or if the user has a low res photo but no high res photo. This field is primarily for use in About Me and for other uses it's recommended to use the DiffData values directly instead. The cutoff is based on a heuristic determined in go/comparing-profile-photos",
        ),
    ] = None
    """
    True if photo diff is greater than 0.01 on any color band, or if the user has a low res photo but no high res photo. This field is primarily for use in About Me and for other uses it's recommended to use the DiffData values directly instead. The cutoff is based on a heuristic determined in go/comparing-profile-photos
    """

    low_res_data: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lowResData"),
        pydantic.Field(
            alias="lowResData", description="Only present if the photo diff is greater than 0.01 on any color band."
        ),
    ] = None
    """
    Only present if the photo diff is greater than 0.01 on any color band.
    """

    low_res_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lowResUrl"), pydantic.Field(alias="lowResUrl")
    ] = None
    monogram_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="monogramUrl"), pydantic.Field(alias="monogramUrl")
    ] = None
    private_low_res_acl: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="privateLowResAcl"),
        pydantic.Field(alias="privateLowResAcl", description="True if the low-res photo has a private ACL set."),
    ] = None
    """
    True if the low-res photo has a private ACL set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
