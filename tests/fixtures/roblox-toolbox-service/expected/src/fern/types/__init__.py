



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .asset import Asset
    from .asset_sub_type import AssetSubType
    from .audio import Audio
    from .audio_type import AudioType
    from .bad_request_error_body import BadRequestErrorBody
    from .correction_state import CorrectionState
    from .creator_model_v2 import CreatorModelV2
    from .creator_store_asset import CreatorStoreAsset
    from .creator_store_asset_asset import CreatorStoreAssetAsset
    from .creator_store_product import CreatorStoreProduct
    from .creator_type import CreatorType
    from .decal import Decal
    from .decimal import Decimal
    from .filter_sort_range import FilterSortRange
    from .forbidden_error_body import ForbiddenErrorBody
    from .home_assets_response import HomeAssetsResponse
    from .http_validation_problem_details import HttpValidationProblemDetails
    from .i_search_debug_info import ISearchDebugInfo
    from .i_search_debug_info_additional_impl_data import ISearchDebugInfoAdditionalImplData
    from .i_search_debug_info_library_query_options import ISearchDebugInfoLibraryQueryOptions
    from .image_search_status import ImageSearchStatus
    from .instance_counts import InstanceCounts
    from .library_query_options import LibraryQueryOptions
    from .link_type import LinkType
    from .mesh_part import MeshPart
    from .model import Model
    from .model_instance_type import ModelInstanceType
    from .model_sub_type import ModelSubType
    from .money import Money
    from .music import Music
    from .music_chart_type import MusicChartType
    from .not_found_error_body import NotFoundErrorBody
    from .object_mesh_summary import ObjectMeshSummary
    from .plugin import Plugin
    from .preview_assets_model import PreviewAssetsModel
    from .problem_details import ProblemDetails
    from .query_facets import QueryFacets
    from .query_option_config_element import QueryOptionConfigElement
    from .ranking_type import RankingType
    from .search_audio_type_model import SearchAudioTypeModel
    from .search_category_type import SearchCategoryType
    from .search_creator_store_assets_response import SearchCreatorStoreAssetsResponse
    from .search_view import SearchView
    from .social_link_model import SocialLinkModel
    from .sort_by_ranking_score import SortByRankingScore
    from .sort_category import SortCategory
    from .sort_direction import SortDirection
    from .sortable_audience_type import SortableAudienceType
    from .sound_effect import SoundEffect
    from .spell_checker_result import SpellCheckerResult
    from .subcategory_model import SubcategoryModel
    from .subcategory_query_params import SubcategoryQueryParams
    from .subcategory_thumbnail import SubcategoryThumbnail
    from .threshold_with_fallback import ThresholdWithFallback
    from .too_many_requests_error_body import TooManyRequestsErrorBody
    from .toolbox_item import ToolboxItem
    from .toolbox_item_api_page_response import ToolboxItemApiPageResponse
    from .toolbox_item_debug_info import ToolboxItemDebugInfo
    from .toolbox_items_page_response import ToolboxItemsPageResponse
    from .ui_sort_intent import UiSortIntent
    from .voting_model import VotingModel
_dynamic_imports: typing.Dict[str, str] = {
    "Asset": ".asset",
    "AssetSubType": ".asset_sub_type",
    "Audio": ".audio",
    "AudioType": ".audio_type",
    "BadRequestErrorBody": ".bad_request_error_body",
    "CorrectionState": ".correction_state",
    "CreatorModelV2": ".creator_model_v2",
    "CreatorStoreAsset": ".creator_store_asset",
    "CreatorStoreAssetAsset": ".creator_store_asset_asset",
    "CreatorStoreProduct": ".creator_store_product",
    "CreatorType": ".creator_type",
    "Decal": ".decal",
    "Decimal": ".decimal",
    "FilterSortRange": ".filter_sort_range",
    "ForbiddenErrorBody": ".forbidden_error_body",
    "HomeAssetsResponse": ".home_assets_response",
    "HttpValidationProblemDetails": ".http_validation_problem_details",
    "ISearchDebugInfo": ".i_search_debug_info",
    "ISearchDebugInfoAdditionalImplData": ".i_search_debug_info_additional_impl_data",
    "ISearchDebugInfoLibraryQueryOptions": ".i_search_debug_info_library_query_options",
    "ImageSearchStatus": ".image_search_status",
    "InstanceCounts": ".instance_counts",
    "LibraryQueryOptions": ".library_query_options",
    "LinkType": ".link_type",
    "MeshPart": ".mesh_part",
    "Model": ".model",
    "ModelInstanceType": ".model_instance_type",
    "ModelSubType": ".model_sub_type",
    "Money": ".money",
    "Music": ".music",
    "MusicChartType": ".music_chart_type",
    "NotFoundErrorBody": ".not_found_error_body",
    "ObjectMeshSummary": ".object_mesh_summary",
    "Plugin": ".plugin",
    "PreviewAssetsModel": ".preview_assets_model",
    "ProblemDetails": ".problem_details",
    "QueryFacets": ".query_facets",
    "QueryOptionConfigElement": ".query_option_config_element",
    "RankingType": ".ranking_type",
    "SearchAudioTypeModel": ".search_audio_type_model",
    "SearchCategoryType": ".search_category_type",
    "SearchCreatorStoreAssetsResponse": ".search_creator_store_assets_response",
    "SearchView": ".search_view",
    "SocialLinkModel": ".social_link_model",
    "SortByRankingScore": ".sort_by_ranking_score",
    "SortCategory": ".sort_category",
    "SortDirection": ".sort_direction",
    "SortableAudienceType": ".sortable_audience_type",
    "SoundEffect": ".sound_effect",
    "SpellCheckerResult": ".spell_checker_result",
    "SubcategoryModel": ".subcategory_model",
    "SubcategoryQueryParams": ".subcategory_query_params",
    "SubcategoryThumbnail": ".subcategory_thumbnail",
    "ThresholdWithFallback": ".threshold_with_fallback",
    "TooManyRequestsErrorBody": ".too_many_requests_error_body",
    "ToolboxItem": ".toolbox_item",
    "ToolboxItemApiPageResponse": ".toolbox_item_api_page_response",
    "ToolboxItemDebugInfo": ".toolbox_item_debug_info",
    "ToolboxItemsPageResponse": ".toolbox_items_page_response",
    "UiSortIntent": ".ui_sort_intent",
    "VotingModel": ".voting_model",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "Asset",
    "AssetSubType",
    "Audio",
    "AudioType",
    "BadRequestErrorBody",
    "CorrectionState",
    "CreatorModelV2",
    "CreatorStoreAsset",
    "CreatorStoreAssetAsset",
    "CreatorStoreProduct",
    "CreatorType",
    "Decal",
    "Decimal",
    "FilterSortRange",
    "ForbiddenErrorBody",
    "HomeAssetsResponse",
    "HttpValidationProblemDetails",
    "ISearchDebugInfo",
    "ISearchDebugInfoAdditionalImplData",
    "ISearchDebugInfoLibraryQueryOptions",
    "ImageSearchStatus",
    "InstanceCounts",
    "LibraryQueryOptions",
    "LinkType",
    "MeshPart",
    "Model",
    "ModelInstanceType",
    "ModelSubType",
    "Money",
    "Music",
    "MusicChartType",
    "NotFoundErrorBody",
    "ObjectMeshSummary",
    "Plugin",
    "PreviewAssetsModel",
    "ProblemDetails",
    "QueryFacets",
    "QueryOptionConfigElement",
    "RankingType",
    "SearchAudioTypeModel",
    "SearchCategoryType",
    "SearchCreatorStoreAssetsResponse",
    "SearchView",
    "SocialLinkModel",
    "SortByRankingScore",
    "SortCategory",
    "SortDirection",
    "SortableAudienceType",
    "SoundEffect",
    "SpellCheckerResult",
    "SubcategoryModel",
    "SubcategoryQueryParams",
    "SubcategoryThumbnail",
    "ThresholdWithFallback",
    "TooManyRequestsErrorBody",
    "ToolboxItem",
    "ToolboxItemApiPageResponse",
    "ToolboxItemDebugInfo",
    "ToolboxItemsPageResponse",
    "UiSortIntent",
    "VotingModel",
]
