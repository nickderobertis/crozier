

import typing

from ...types.collection_set_default_request import CollectionSetDefaultRequest
from ...types.collection_update_request import CollectionUpdateRequest

RuntimeContextUpdateCollectionRequestBody = typing.Union[CollectionSetDefaultRequest, CollectionUpdateRequest]
