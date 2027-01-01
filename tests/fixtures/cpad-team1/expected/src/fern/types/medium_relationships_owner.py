

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .medium_relationships_owner_data import MediumRelationshipsOwnerData
from .medium_relationships_owner_links import MediumRelationshipsOwnerLinks


class MediumRelationshipsOwner(UniversalBaseModel):
    """
    User who uploaded this medium
    """

    links: typing.Optional[MediumRelationshipsOwnerLinks] = None
    data: typing.Optional[MediumRelationshipsOwnerData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
