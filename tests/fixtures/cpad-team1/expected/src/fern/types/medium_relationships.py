

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .medium_relationships_owner import MediumRelationshipsOwner


class MediumRelationships(UniversalBaseModel):
    """
    Related resources to this media resource
    """

    owner: typing.Optional[MediumRelationshipsOwner] = pydantic.Field(default=None)
    """
    User who uploaded this medium
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
