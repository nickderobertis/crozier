

import typing

from ...types.empty_array import EmptyArray
from ...types.thing_collection_response import ThingCollectionResponse

GetThingsResponse = typing.Union[ThingCollectionResponse, EmptyArray]
