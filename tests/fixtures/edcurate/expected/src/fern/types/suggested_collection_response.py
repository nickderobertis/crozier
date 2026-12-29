

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .library_collection_response import LibraryCollectionResponse
from .saved_resource_response import SavedResourceResponse


class SuggestedCollectionResponse(UniversalBaseModel):
    collection: LibraryCollectionResponse
    matched_by: str
    resources_count: typing.Optional[int] = None
    publisher_name: typing.Optional[str] = None
    is_cloned_by_user: typing.Optional[bool] = None
    needs_sync: typing.Optional[bool] = None
    resources: typing.Optional[typing.List[SavedResourceResponse]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
