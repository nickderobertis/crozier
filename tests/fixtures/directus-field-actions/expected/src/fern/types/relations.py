

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Relations(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unique identifier for the relation.
    """

    many_collection: typing.Optional[str] = pydantic.Field(default=None)
    """
    Collection that has the field that holds the foreign key.
    """

    many_field: typing.Optional[str] = pydantic.Field(default=None)
    """
    Foreign key. Field that holds the primary key of the related collection.
    """

    one_collection: typing.Optional[str] = pydantic.Field(default=None)
    """
    Collection on the _one_ side of the relationship.
    """

    one_field: typing.Optional[str] = pydantic.Field(default=None)
    """
    Alias column that serves as the _one_ side of the relationship.
    """

    one_collection_field: typing.Optional[str] = None
    one_allowed_collections: typing.Optional[typing.List[str]] = None
    junction_field: typing.Optional[str] = pydantic.Field(default=None)
    """
    Field on the junction table that holds the many field of the related relation.
    """

    sort_field: typing.Optional[str] = None
    one_deselect_action: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
