



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2robot_response import GetApiV2RobotResponse
    from .get_api_v2robot_response_model_details import GetApiV2RobotResponseModelDetails
    from .get_api_v2robot_response_model_details_supported_attachments_item import (
        GetApiV2RobotResponseModelDetailsSupportedAttachmentsItem,
    )
    from .get_api_v2robot_state_attributes_response_item import GetApiV2RobotStateAttributesResponseItem
    from .get_api_v2robot_state_attributes_response_item_one import GetApiV2RobotStateAttributesResponseItemOne
    from .get_api_v2robot_state_attributes_response_item_one_flag import GetApiV2RobotStateAttributesResponseItemOneFlag
    from .get_api_v2robot_state_attributes_response_item_three import GetApiV2RobotStateAttributesResponseItemThree
    from .get_api_v2robot_state_attributes_response_item_three_type import (
        GetApiV2RobotStateAttributesResponseItemThreeType,
    )
    from .get_api_v2robot_state_attributes_response_item_three_value import (
        GetApiV2RobotStateAttributesResponseItemThreeValue,
    )
    from .get_api_v2robot_state_attributes_response_item_two import GetApiV2RobotStateAttributesResponseItemTwo
    from .get_api_v2robot_state_attributes_response_item_two_remaining import (
        GetApiV2RobotStateAttributesResponseItemTwoRemaining,
    )
    from .get_api_v2robot_state_attributes_response_item_two_remaining_unit import (
        GetApiV2RobotStateAttributesResponseItemTwoRemainingUnit,
    )
    from .get_api_v2robot_state_attributes_response_item_zero import GetApiV2RobotStateAttributesResponseItemZero
    from .get_api_v2robot_state_attributes_response_item_zero_type import (
        GetApiV2RobotStateAttributesResponseItemZeroType,
    )
    from .get_api_v2robot_state_map_response import GetApiV2RobotStateMapResponse
    from .get_api_v2robot_state_map_response_entities_item import GetApiV2RobotStateMapResponseEntitiesItem
    from .get_api_v2robot_state_map_response_entities_item_one import GetApiV2RobotStateMapResponseEntitiesItemOne
    from .get_api_v2robot_state_map_response_entities_item_one_type import (
        GetApiV2RobotStateMapResponseEntitiesItemOneType,
    )
    from .get_api_v2robot_state_map_response_entities_item_three import GetApiV2RobotStateMapResponseEntitiesItemThree
    from .get_api_v2robot_state_map_response_entities_item_three_type import (
        GetApiV2RobotStateMapResponseEntitiesItemThreeType,
    )
    from .get_api_v2robot_state_map_response_entities_item_two import GetApiV2RobotStateMapResponseEntitiesItemTwo
    from .get_api_v2robot_state_map_response_entities_item_two_type import (
        GetApiV2RobotStateMapResponseEntitiesItemTwoType,
    )
    from .get_api_v2robot_state_map_response_entities_item_zero import GetApiV2RobotStateMapResponseEntitiesItemZero
    from .get_api_v2robot_state_map_response_entities_item_zero_type import (
        GetApiV2RobotStateMapResponseEntitiesItemZeroType,
    )
    from .get_api_v2robot_state_map_response_layers_item import GetApiV2RobotStateMapResponseLayersItem
    from .get_api_v2robot_state_map_response_layers_item_dimensions import (
        GetApiV2RobotStateMapResponseLayersItemDimensions,
    )
    from .get_api_v2robot_state_map_response_layers_item_dimensions_x import (
        GetApiV2RobotStateMapResponseLayersItemDimensionsX,
    )
    from .get_api_v2robot_state_map_response_layers_item_dimensions_y import (
        GetApiV2RobotStateMapResponseLayersItemDimensionsY,
    )
    from .get_api_v2robot_state_map_response_layers_item_type import GetApiV2RobotStateMapResponseLayersItemType
    from .get_api_v2robot_state_map_response_meta_data import GetApiV2RobotStateMapResponseMetaData
    from .get_api_v2robot_state_map_response_size import GetApiV2RobotStateMapResponseSize
    from .get_api_v2robot_state_map_sse_response import GetApiV2RobotStateMapSseResponse
    from .get_api_v2robot_state_map_sse_response_entities_item import GetApiV2RobotStateMapSseResponseEntitiesItem
    from .get_api_v2robot_state_map_sse_response_entities_item_one import (
        GetApiV2RobotStateMapSseResponseEntitiesItemOne,
    )
    from .get_api_v2robot_state_map_sse_response_entities_item_one_type import (
        GetApiV2RobotStateMapSseResponseEntitiesItemOneType,
    )
    from .get_api_v2robot_state_map_sse_response_entities_item_three import (
        GetApiV2RobotStateMapSseResponseEntitiesItemThree,
    )
    from .get_api_v2robot_state_map_sse_response_entities_item_three_type import (
        GetApiV2RobotStateMapSseResponseEntitiesItemThreeType,
    )
    from .get_api_v2robot_state_map_sse_response_entities_item_two import (
        GetApiV2RobotStateMapSseResponseEntitiesItemTwo,
    )
    from .get_api_v2robot_state_map_sse_response_entities_item_two_type import (
        GetApiV2RobotStateMapSseResponseEntitiesItemTwoType,
    )
    from .get_api_v2robot_state_map_sse_response_entities_item_zero import (
        GetApiV2RobotStateMapSseResponseEntitiesItemZero,
    )
    from .get_api_v2robot_state_map_sse_response_entities_item_zero_type import (
        GetApiV2RobotStateMapSseResponseEntitiesItemZeroType,
    )
    from .get_api_v2robot_state_map_sse_response_layers_item import GetApiV2RobotStateMapSseResponseLayersItem
    from .get_api_v2robot_state_map_sse_response_layers_item_dimensions import (
        GetApiV2RobotStateMapSseResponseLayersItemDimensions,
    )
    from .get_api_v2robot_state_map_sse_response_layers_item_dimensions_x import (
        GetApiV2RobotStateMapSseResponseLayersItemDimensionsX,
    )
    from .get_api_v2robot_state_map_sse_response_layers_item_dimensions_y import (
        GetApiV2RobotStateMapSseResponseLayersItemDimensionsY,
    )
    from .get_api_v2robot_state_map_sse_response_layers_item_type import GetApiV2RobotStateMapSseResponseLayersItemType
    from .get_api_v2robot_state_map_sse_response_meta_data import GetApiV2RobotStateMapSseResponseMetaData
    from .get_api_v2robot_state_map_sse_response_size import GetApiV2RobotStateMapSseResponseSize
    from .get_api_v2robot_state_response import GetApiV2RobotStateResponse
    from .get_api_v2robot_state_response_attributes_item import GetApiV2RobotStateResponseAttributesItem
    from .get_api_v2robot_state_response_attributes_item_one import GetApiV2RobotStateResponseAttributesItemOne
    from .get_api_v2robot_state_response_attributes_item_one_flag import GetApiV2RobotStateResponseAttributesItemOneFlag
    from .get_api_v2robot_state_response_attributes_item_three import GetApiV2RobotStateResponseAttributesItemThree
    from .get_api_v2robot_state_response_attributes_item_three_type import (
        GetApiV2RobotStateResponseAttributesItemThreeType,
    )
    from .get_api_v2robot_state_response_attributes_item_three_value import (
        GetApiV2RobotStateResponseAttributesItemThreeValue,
    )
    from .get_api_v2robot_state_response_attributes_item_two import GetApiV2RobotStateResponseAttributesItemTwo
    from .get_api_v2robot_state_response_attributes_item_two_remaining import (
        GetApiV2RobotStateResponseAttributesItemTwoRemaining,
    )
    from .get_api_v2robot_state_response_attributes_item_two_remaining_unit import (
        GetApiV2RobotStateResponseAttributesItemTwoRemainingUnit,
    )
    from .get_api_v2robot_state_response_attributes_item_zero import GetApiV2RobotStateResponseAttributesItemZero
    from .get_api_v2robot_state_response_attributes_item_zero_type import (
        GetApiV2RobotStateResponseAttributesItemZeroType,
    )
    from .get_api_v2robot_state_response_map import GetApiV2RobotStateResponseMap
    from .get_api_v2robot_state_response_map_entities_item import GetApiV2RobotStateResponseMapEntitiesItem
    from .get_api_v2robot_state_response_map_entities_item_one import GetApiV2RobotStateResponseMapEntitiesItemOne
    from .get_api_v2robot_state_response_map_entities_item_one_type import (
        GetApiV2RobotStateResponseMapEntitiesItemOneType,
    )
    from .get_api_v2robot_state_response_map_entities_item_three import GetApiV2RobotStateResponseMapEntitiesItemThree
    from .get_api_v2robot_state_response_map_entities_item_three_type import (
        GetApiV2RobotStateResponseMapEntitiesItemThreeType,
    )
    from .get_api_v2robot_state_response_map_entities_item_two import GetApiV2RobotStateResponseMapEntitiesItemTwo
    from .get_api_v2robot_state_response_map_entities_item_two_type import (
        GetApiV2RobotStateResponseMapEntitiesItemTwoType,
    )
    from .get_api_v2robot_state_response_map_entities_item_zero import GetApiV2RobotStateResponseMapEntitiesItemZero
    from .get_api_v2robot_state_response_map_entities_item_zero_type import (
        GetApiV2RobotStateResponseMapEntitiesItemZeroType,
    )
    from .get_api_v2robot_state_response_map_layers_item import GetApiV2RobotStateResponseMapLayersItem
    from .get_api_v2robot_state_response_map_layers_item_dimensions import (
        GetApiV2RobotStateResponseMapLayersItemDimensions,
    )
    from .get_api_v2robot_state_response_map_layers_item_dimensions_x import (
        GetApiV2RobotStateResponseMapLayersItemDimensionsX,
    )
    from .get_api_v2robot_state_response_map_layers_item_dimensions_y import (
        GetApiV2RobotStateResponseMapLayersItemDimensionsY,
    )
    from .get_api_v2robot_state_response_map_layers_item_type import GetApiV2RobotStateResponseMapLayersItemType
    from .get_api_v2robot_state_response_map_meta_data import GetApiV2RobotStateResponseMapMetaData
    from .get_api_v2robot_state_response_map_size import GetApiV2RobotStateResponseMapSize
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2RobotResponse": ".get_api_v2robot_response",
    "GetApiV2RobotResponseModelDetails": ".get_api_v2robot_response_model_details",
    "GetApiV2RobotResponseModelDetailsSupportedAttachmentsItem": ".get_api_v2robot_response_model_details_supported_attachments_item",
    "GetApiV2RobotStateAttributesResponseItem": ".get_api_v2robot_state_attributes_response_item",
    "GetApiV2RobotStateAttributesResponseItemOne": ".get_api_v2robot_state_attributes_response_item_one",
    "GetApiV2RobotStateAttributesResponseItemOneFlag": ".get_api_v2robot_state_attributes_response_item_one_flag",
    "GetApiV2RobotStateAttributesResponseItemThree": ".get_api_v2robot_state_attributes_response_item_three",
    "GetApiV2RobotStateAttributesResponseItemThreeType": ".get_api_v2robot_state_attributes_response_item_three_type",
    "GetApiV2RobotStateAttributesResponseItemThreeValue": ".get_api_v2robot_state_attributes_response_item_three_value",
    "GetApiV2RobotStateAttributesResponseItemTwo": ".get_api_v2robot_state_attributes_response_item_two",
    "GetApiV2RobotStateAttributesResponseItemTwoRemaining": ".get_api_v2robot_state_attributes_response_item_two_remaining",
    "GetApiV2RobotStateAttributesResponseItemTwoRemainingUnit": ".get_api_v2robot_state_attributes_response_item_two_remaining_unit",
    "GetApiV2RobotStateAttributesResponseItemZero": ".get_api_v2robot_state_attributes_response_item_zero",
    "GetApiV2RobotStateAttributesResponseItemZeroType": ".get_api_v2robot_state_attributes_response_item_zero_type",
    "GetApiV2RobotStateMapResponse": ".get_api_v2robot_state_map_response",
    "GetApiV2RobotStateMapResponseEntitiesItem": ".get_api_v2robot_state_map_response_entities_item",
    "GetApiV2RobotStateMapResponseEntitiesItemOne": ".get_api_v2robot_state_map_response_entities_item_one",
    "GetApiV2RobotStateMapResponseEntitiesItemOneType": ".get_api_v2robot_state_map_response_entities_item_one_type",
    "GetApiV2RobotStateMapResponseEntitiesItemThree": ".get_api_v2robot_state_map_response_entities_item_three",
    "GetApiV2RobotStateMapResponseEntitiesItemThreeType": ".get_api_v2robot_state_map_response_entities_item_three_type",
    "GetApiV2RobotStateMapResponseEntitiesItemTwo": ".get_api_v2robot_state_map_response_entities_item_two",
    "GetApiV2RobotStateMapResponseEntitiesItemTwoType": ".get_api_v2robot_state_map_response_entities_item_two_type",
    "GetApiV2RobotStateMapResponseEntitiesItemZero": ".get_api_v2robot_state_map_response_entities_item_zero",
    "GetApiV2RobotStateMapResponseEntitiesItemZeroType": ".get_api_v2robot_state_map_response_entities_item_zero_type",
    "GetApiV2RobotStateMapResponseLayersItem": ".get_api_v2robot_state_map_response_layers_item",
    "GetApiV2RobotStateMapResponseLayersItemDimensions": ".get_api_v2robot_state_map_response_layers_item_dimensions",
    "GetApiV2RobotStateMapResponseLayersItemDimensionsX": ".get_api_v2robot_state_map_response_layers_item_dimensions_x",
    "GetApiV2RobotStateMapResponseLayersItemDimensionsY": ".get_api_v2robot_state_map_response_layers_item_dimensions_y",
    "GetApiV2RobotStateMapResponseLayersItemType": ".get_api_v2robot_state_map_response_layers_item_type",
    "GetApiV2RobotStateMapResponseMetaData": ".get_api_v2robot_state_map_response_meta_data",
    "GetApiV2RobotStateMapResponseSize": ".get_api_v2robot_state_map_response_size",
    "GetApiV2RobotStateMapSseResponse": ".get_api_v2robot_state_map_sse_response",
    "GetApiV2RobotStateMapSseResponseEntitiesItem": ".get_api_v2robot_state_map_sse_response_entities_item",
    "GetApiV2RobotStateMapSseResponseEntitiesItemOne": ".get_api_v2robot_state_map_sse_response_entities_item_one",
    "GetApiV2RobotStateMapSseResponseEntitiesItemOneType": ".get_api_v2robot_state_map_sse_response_entities_item_one_type",
    "GetApiV2RobotStateMapSseResponseEntitiesItemThree": ".get_api_v2robot_state_map_sse_response_entities_item_three",
    "GetApiV2RobotStateMapSseResponseEntitiesItemThreeType": ".get_api_v2robot_state_map_sse_response_entities_item_three_type",
    "GetApiV2RobotStateMapSseResponseEntitiesItemTwo": ".get_api_v2robot_state_map_sse_response_entities_item_two",
    "GetApiV2RobotStateMapSseResponseEntitiesItemTwoType": ".get_api_v2robot_state_map_sse_response_entities_item_two_type",
    "GetApiV2RobotStateMapSseResponseEntitiesItemZero": ".get_api_v2robot_state_map_sse_response_entities_item_zero",
    "GetApiV2RobotStateMapSseResponseEntitiesItemZeroType": ".get_api_v2robot_state_map_sse_response_entities_item_zero_type",
    "GetApiV2RobotStateMapSseResponseLayersItem": ".get_api_v2robot_state_map_sse_response_layers_item",
    "GetApiV2RobotStateMapSseResponseLayersItemDimensions": ".get_api_v2robot_state_map_sse_response_layers_item_dimensions",
    "GetApiV2RobotStateMapSseResponseLayersItemDimensionsX": ".get_api_v2robot_state_map_sse_response_layers_item_dimensions_x",
    "GetApiV2RobotStateMapSseResponseLayersItemDimensionsY": ".get_api_v2robot_state_map_sse_response_layers_item_dimensions_y",
    "GetApiV2RobotStateMapSseResponseLayersItemType": ".get_api_v2robot_state_map_sse_response_layers_item_type",
    "GetApiV2RobotStateMapSseResponseMetaData": ".get_api_v2robot_state_map_sse_response_meta_data",
    "GetApiV2RobotStateMapSseResponseSize": ".get_api_v2robot_state_map_sse_response_size",
    "GetApiV2RobotStateResponse": ".get_api_v2robot_state_response",
    "GetApiV2RobotStateResponseAttributesItem": ".get_api_v2robot_state_response_attributes_item",
    "GetApiV2RobotStateResponseAttributesItemOne": ".get_api_v2robot_state_response_attributes_item_one",
    "GetApiV2RobotStateResponseAttributesItemOneFlag": ".get_api_v2robot_state_response_attributes_item_one_flag",
    "GetApiV2RobotStateResponseAttributesItemThree": ".get_api_v2robot_state_response_attributes_item_three",
    "GetApiV2RobotStateResponseAttributesItemThreeType": ".get_api_v2robot_state_response_attributes_item_three_type",
    "GetApiV2RobotStateResponseAttributesItemThreeValue": ".get_api_v2robot_state_response_attributes_item_three_value",
    "GetApiV2RobotStateResponseAttributesItemTwo": ".get_api_v2robot_state_response_attributes_item_two",
    "GetApiV2RobotStateResponseAttributesItemTwoRemaining": ".get_api_v2robot_state_response_attributes_item_two_remaining",
    "GetApiV2RobotStateResponseAttributesItemTwoRemainingUnit": ".get_api_v2robot_state_response_attributes_item_two_remaining_unit",
    "GetApiV2RobotStateResponseAttributesItemZero": ".get_api_v2robot_state_response_attributes_item_zero",
    "GetApiV2RobotStateResponseAttributesItemZeroType": ".get_api_v2robot_state_response_attributes_item_zero_type",
    "GetApiV2RobotStateResponseMap": ".get_api_v2robot_state_response_map",
    "GetApiV2RobotStateResponseMapEntitiesItem": ".get_api_v2robot_state_response_map_entities_item",
    "GetApiV2RobotStateResponseMapEntitiesItemOne": ".get_api_v2robot_state_response_map_entities_item_one",
    "GetApiV2RobotStateResponseMapEntitiesItemOneType": ".get_api_v2robot_state_response_map_entities_item_one_type",
    "GetApiV2RobotStateResponseMapEntitiesItemThree": ".get_api_v2robot_state_response_map_entities_item_three",
    "GetApiV2RobotStateResponseMapEntitiesItemThreeType": ".get_api_v2robot_state_response_map_entities_item_three_type",
    "GetApiV2RobotStateResponseMapEntitiesItemTwo": ".get_api_v2robot_state_response_map_entities_item_two",
    "GetApiV2RobotStateResponseMapEntitiesItemTwoType": ".get_api_v2robot_state_response_map_entities_item_two_type",
    "GetApiV2RobotStateResponseMapEntitiesItemZero": ".get_api_v2robot_state_response_map_entities_item_zero",
    "GetApiV2RobotStateResponseMapEntitiesItemZeroType": ".get_api_v2robot_state_response_map_entities_item_zero_type",
    "GetApiV2RobotStateResponseMapLayersItem": ".get_api_v2robot_state_response_map_layers_item",
    "GetApiV2RobotStateResponseMapLayersItemDimensions": ".get_api_v2robot_state_response_map_layers_item_dimensions",
    "GetApiV2RobotStateResponseMapLayersItemDimensionsX": ".get_api_v2robot_state_response_map_layers_item_dimensions_x",
    "GetApiV2RobotStateResponseMapLayersItemDimensionsY": ".get_api_v2robot_state_response_map_layers_item_dimensions_y",
    "GetApiV2RobotStateResponseMapLayersItemType": ".get_api_v2robot_state_response_map_layers_item_type",
    "GetApiV2RobotStateResponseMapMetaData": ".get_api_v2robot_state_response_map_meta_data",
    "GetApiV2RobotStateResponseMapSize": ".get_api_v2robot_state_response_map_size",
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
    "GetApiV2RobotResponse",
    "GetApiV2RobotResponseModelDetails",
    "GetApiV2RobotResponseModelDetailsSupportedAttachmentsItem",
    "GetApiV2RobotStateAttributesResponseItem",
    "GetApiV2RobotStateAttributesResponseItemOne",
    "GetApiV2RobotStateAttributesResponseItemOneFlag",
    "GetApiV2RobotStateAttributesResponseItemThree",
    "GetApiV2RobotStateAttributesResponseItemThreeType",
    "GetApiV2RobotStateAttributesResponseItemThreeValue",
    "GetApiV2RobotStateAttributesResponseItemTwo",
    "GetApiV2RobotStateAttributesResponseItemTwoRemaining",
    "GetApiV2RobotStateAttributesResponseItemTwoRemainingUnit",
    "GetApiV2RobotStateAttributesResponseItemZero",
    "GetApiV2RobotStateAttributesResponseItemZeroType",
    "GetApiV2RobotStateMapResponse",
    "GetApiV2RobotStateMapResponseEntitiesItem",
    "GetApiV2RobotStateMapResponseEntitiesItemOne",
    "GetApiV2RobotStateMapResponseEntitiesItemOneType",
    "GetApiV2RobotStateMapResponseEntitiesItemThree",
    "GetApiV2RobotStateMapResponseEntitiesItemThreeType",
    "GetApiV2RobotStateMapResponseEntitiesItemTwo",
    "GetApiV2RobotStateMapResponseEntitiesItemTwoType",
    "GetApiV2RobotStateMapResponseEntitiesItemZero",
    "GetApiV2RobotStateMapResponseEntitiesItemZeroType",
    "GetApiV2RobotStateMapResponseLayersItem",
    "GetApiV2RobotStateMapResponseLayersItemDimensions",
    "GetApiV2RobotStateMapResponseLayersItemDimensionsX",
    "GetApiV2RobotStateMapResponseLayersItemDimensionsY",
    "GetApiV2RobotStateMapResponseLayersItemType",
    "GetApiV2RobotStateMapResponseMetaData",
    "GetApiV2RobotStateMapResponseSize",
    "GetApiV2RobotStateMapSseResponse",
    "GetApiV2RobotStateMapSseResponseEntitiesItem",
    "GetApiV2RobotStateMapSseResponseEntitiesItemOne",
    "GetApiV2RobotStateMapSseResponseEntitiesItemOneType",
    "GetApiV2RobotStateMapSseResponseEntitiesItemThree",
    "GetApiV2RobotStateMapSseResponseEntitiesItemThreeType",
    "GetApiV2RobotStateMapSseResponseEntitiesItemTwo",
    "GetApiV2RobotStateMapSseResponseEntitiesItemTwoType",
    "GetApiV2RobotStateMapSseResponseEntitiesItemZero",
    "GetApiV2RobotStateMapSseResponseEntitiesItemZeroType",
    "GetApiV2RobotStateMapSseResponseLayersItem",
    "GetApiV2RobotStateMapSseResponseLayersItemDimensions",
    "GetApiV2RobotStateMapSseResponseLayersItemDimensionsX",
    "GetApiV2RobotStateMapSseResponseLayersItemDimensionsY",
    "GetApiV2RobotStateMapSseResponseLayersItemType",
    "GetApiV2RobotStateMapSseResponseMetaData",
    "GetApiV2RobotStateMapSseResponseSize",
    "GetApiV2RobotStateResponse",
    "GetApiV2RobotStateResponseAttributesItem",
    "GetApiV2RobotStateResponseAttributesItemOne",
    "GetApiV2RobotStateResponseAttributesItemOneFlag",
    "GetApiV2RobotStateResponseAttributesItemThree",
    "GetApiV2RobotStateResponseAttributesItemThreeType",
    "GetApiV2RobotStateResponseAttributesItemThreeValue",
    "GetApiV2RobotStateResponseAttributesItemTwo",
    "GetApiV2RobotStateResponseAttributesItemTwoRemaining",
    "GetApiV2RobotStateResponseAttributesItemTwoRemainingUnit",
    "GetApiV2RobotStateResponseAttributesItemZero",
    "GetApiV2RobotStateResponseAttributesItemZeroType",
    "GetApiV2RobotStateResponseMap",
    "GetApiV2RobotStateResponseMapEntitiesItem",
    "GetApiV2RobotStateResponseMapEntitiesItemOne",
    "GetApiV2RobotStateResponseMapEntitiesItemOneType",
    "GetApiV2RobotStateResponseMapEntitiesItemThree",
    "GetApiV2RobotStateResponseMapEntitiesItemThreeType",
    "GetApiV2RobotStateResponseMapEntitiesItemTwo",
    "GetApiV2RobotStateResponseMapEntitiesItemTwoType",
    "GetApiV2RobotStateResponseMapEntitiesItemZero",
    "GetApiV2RobotStateResponseMapEntitiesItemZeroType",
    "GetApiV2RobotStateResponseMapLayersItem",
    "GetApiV2RobotStateResponseMapLayersItemDimensions",
    "GetApiV2RobotStateResponseMapLayersItemDimensionsX",
    "GetApiV2RobotStateResponseMapLayersItemDimensionsY",
    "GetApiV2RobotStateResponseMapLayersItemType",
    "GetApiV2RobotStateResponseMapMetaData",
    "GetApiV2RobotStateResponseMapSize",
]
