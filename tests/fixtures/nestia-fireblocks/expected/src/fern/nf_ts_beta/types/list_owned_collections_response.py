

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.collection_ownership_response import CollectionOwnershipResponse
from ...types.paging import Paging


class ListOwnedCollectionsResponse(UniversalBaseModel):
    paging: typing.Optional[Paging] = None
    data: typing.Optional[typing.List[CollectionOwnershipResponse]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
