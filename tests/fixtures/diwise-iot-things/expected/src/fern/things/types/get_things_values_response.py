

import typing

from ...types.empty_array import EmptyArray
from ...types.grouped_value_collection_response import GroupedValueCollectionResponse
from ...types.value_collection_response import ValueCollectionResponse

GetThingsValuesResponse = typing.Union[ValueCollectionResponse, GroupedValueCollectionResponse, EmptyArray]
