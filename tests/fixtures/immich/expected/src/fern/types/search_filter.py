

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bool_filter import BoolFilter
from .date_filter import DateFilter
from .date_filter_nullable import DateFilterNullable
from .enum_filter_asset_type import EnumFilterAssetType
from .enum_filter_asset_visibility import EnumFilterAssetVisibility
from .id_filter import IdFilter
from .id_filter_nullable import IdFilterNullable
from .ids_filter import IdsFilter
from .number_filter import NumberFilter
from .number_filter_nullable import NumberFilterNullable
from .search_filter_branch import SearchFilterBranch
from .string_filter import StringFilter
from .string_filter_nullable import StringFilterNullable
from .string_pattern_filter import StringPatternFilter
from .string_similarity_filter import StringSimilarityFilter


class SearchFilter(UniversalBaseModel):
    album_ids: typing_extensions.Annotated[
        typing.Optional[IdsFilter], FieldMetadata(alias="albumIds"), pydantic.Field(alias="albumIds")
    ] = None
    checksum: typing.Optional[StringFilter] = None
    city: typing.Optional[StringFilterNullable] = None
    country: typing.Optional[StringFilterNullable] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[DateFilter], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    description: typing.Optional[StringPatternFilter] = None
    encoded_video_path: typing_extensions.Annotated[
        typing.Optional[StringFilter], FieldMetadata(alias="encodedVideoPath"), pydantic.Field(alias="encodedVideoPath")
    ] = None
    file_size_in_bytes: typing_extensions.Annotated[
        typing.Optional[NumberFilter], FieldMetadata(alias="fileSizeInBytes"), pydantic.Field(alias="fileSizeInBytes")
    ] = None
    has_albums: typing_extensions.Annotated[
        typing.Optional[BoolFilter], FieldMetadata(alias="hasAlbums"), pydantic.Field(alias="hasAlbums")
    ] = None
    has_people: typing_extensions.Annotated[
        typing.Optional[BoolFilter], FieldMetadata(alias="hasPeople"), pydantic.Field(alias="hasPeople")
    ] = None
    has_tags: typing_extensions.Annotated[
        typing.Optional[BoolFilter], FieldMetadata(alias="hasTags"), pydantic.Field(alias="hasTags")
    ] = None
    id: typing.Optional[IdFilter] = None
    is_encoded: typing_extensions.Annotated[
        typing.Optional[BoolFilter], FieldMetadata(alias="isEncoded"), pydantic.Field(alias="isEncoded")
    ] = None
    is_favorite: typing_extensions.Annotated[
        typing.Optional[BoolFilter], FieldMetadata(alias="isFavorite"), pydantic.Field(alias="isFavorite")
    ] = None
    is_motion: typing_extensions.Annotated[
        typing.Optional[BoolFilter], FieldMetadata(alias="isMotion"), pydantic.Field(alias="isMotion")
    ] = None
    is_offline: typing_extensions.Annotated[
        typing.Optional[BoolFilter], FieldMetadata(alias="isOffline"), pydantic.Field(alias="isOffline")
    ] = None
    lens_model: typing_extensions.Annotated[
        typing.Optional[StringFilterNullable], FieldMetadata(alias="lensModel"), pydantic.Field(alias="lensModel")
    ] = None
    library_id: typing_extensions.Annotated[
        typing.Optional[IdFilterNullable], FieldMetadata(alias="libraryId"), pydantic.Field(alias="libraryId")
    ] = None
    make: typing.Optional[StringFilterNullable] = None
    model: typing.Optional[StringFilterNullable] = None
    ocr: typing.Optional[StringSimilarityFilter] = None
    or_: typing_extensions.Annotated[
        typing.Optional[typing.List[SearchFilterBranch]], FieldMetadata(alias="or"), pydantic.Field(alias="or")
    ] = None
    original_file_name: typing_extensions.Annotated[
        typing.Optional[StringPatternFilter],
        FieldMetadata(alias="originalFileName"),
        pydantic.Field(alias="originalFileName"),
    ] = None
    original_path: typing_extensions.Annotated[
        typing.Optional[StringPatternFilter], FieldMetadata(alias="originalPath"), pydantic.Field(alias="originalPath")
    ] = None
    person_ids: typing_extensions.Annotated[
        typing.Optional[IdsFilter], FieldMetadata(alias="personIds"), pydantic.Field(alias="personIds")
    ] = None
    rating: typing.Optional[NumberFilterNullable] = None
    state: typing.Optional[StringFilterNullable] = None
    tag_ids: typing_extensions.Annotated[
        typing.Optional[IdsFilter], FieldMetadata(alias="tagIds"), pydantic.Field(alias="tagIds")
    ] = None
    taken_at: typing_extensions.Annotated[
        typing.Optional[DateFilter], FieldMetadata(alias="takenAt"), pydantic.Field(alias="takenAt")
    ] = None
    trashed_at: typing_extensions.Annotated[
        typing.Optional[DateFilterNullable], FieldMetadata(alias="trashedAt"), pydantic.Field(alias="trashedAt")
    ] = None
    type: typing.Optional[EnumFilterAssetType] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[DateFilter], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    visibility: typing.Optional[EnumFilterAssetVisibility] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
