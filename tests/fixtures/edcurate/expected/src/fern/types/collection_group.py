

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .library_collection_response import LibraryCollectionResponse
from .saved_resource_response import SavedResourceResponse


class CollectionGroup(UniversalBaseModel):
    """
    A collection of saved resources.
    """

    collection: LibraryCollectionResponse
    items: typing.List[SavedResourceResponse]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
