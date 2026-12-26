

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_sub_type import AssetSubType
from .audio_type import AudioType
from .creator_type import CreatorType
from .music_chart_type import MusicChartType
from .sort_direction import SortDirection
from .ui_sort_intent import UiSortIntent


class SubcategoryQueryParams(UniversalBaseModel):
    """
    The parameters we'll use when querying assets
    NOTE: All fields *must* be nullable to avoid improper filtering
    """

    keyword: typing.Optional[str] = pydantic.Field(default=None)
    """
    The search keyword to use
    """

    asset_sub_types: typing_extensions.Annotated[
        typing.Optional[typing.List[AssetSubType]],
        FieldMetadata(alias="assetSubTypes"),
        pydantic.Field(alias="assetSubTypes", description="A list of subtypes to use (e.g. MaterialPack, Ad, etc.)"),
    ] = None
    """
    A list of subtypes to use (e.g. MaterialPack, Ad, etc.)
    """

    creator_target_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="creatorTargetId"),
        pydantic.Field(alias="creatorTargetId", description="The creator target ID filter."),
    ] = None
    """
    The creator target ID filter.
    """

    creator_type: typing_extensions.Annotated[
        typing.Optional[CreatorType],
        FieldMetadata(alias="creatorType"),
        pydantic.Field(alias="creatorType", description="The creator type ID."),
    ] = None
    """
    The creator type ID.
    """

    exclude_asset_sub_types: typing_extensions.Annotated[
        typing.Optional[typing.List[AssetSubType]],
        FieldMetadata(alias="excludeAssetSubTypes"),
        pydantic.Field(
            alias="excludeAssetSubTypes",
            description="A list of subtype to remove https://jira.rbx.com/browse/STM-2597.",
        ),
    ] = None
    """
    A list of subtype to remove https://jira.rbx.com/browse/STM-2597.
    """

    audio_types: typing_extensions.Annotated[
        typing.Optional[typing.List[AudioType]],
        FieldMetadata(alias="audioTypes"),
        pydantic.Field(
            alias="audioTypes", description="A list of audio types to include (e.g. Music, SoundEffect, Unknown)."
        ),
    ] = None
    """
    A list of audio types to include (e.g. Music, SoundEffect, Unknown).
    """

    ui_sort_intent: typing_extensions.Annotated[
        typing.Optional[UiSortIntent],
        FieldMetadata(alias="uiSortIntent"),
        pydantic.Field(alias="uiSortIntent", description="The UI sort intent."),
    ] = None
    """
    The UI sort intent.
    """

    sort_direction: typing_extensions.Annotated[
        typing.Optional[SortDirection],
        FieldMetadata(alias="sortDirection"),
        pydantic.Field(alias="sortDirection", description="The sort direction."),
    ] = None
    """
    The sort direction.
    """

    music_chart_type: typing_extensions.Annotated[
        typing.Optional[MusicChartType],
        FieldMetadata(alias="musicChartType"),
        pydantic.Field(alias="musicChartType", description="The music chart type."),
    ] = None
    """
    The music chart type.
    """

    category_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="categoryPath"),
        pydantic.Field(
            alias="categoryPath", description="The taxonomy category path slug to use for category filtering"
        ),
    ] = None
    """
    The taxonomy category path slug to use for category filtering
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
