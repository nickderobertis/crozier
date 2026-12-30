

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Relationship(UniversalBaseModel):
    id: str
    relation_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="relationType"),
        pydantic.Field(
            alias="relationType", description="Type of relationship (e.g., partner, parent, child, sibling, friend)"
        ),
    ]
    """
    Type of relationship (e.g., partner, parent, child, sibling, friend)
    """

    side_a_user_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sideAUserId"),
        pydantic.Field(alias="sideAUserId", description="User ID on side A (if relationship involves a user/system)"),
    ] = None
    """
    User ID on side A (if relationship involves a user/system)
    """

    side_a_alter_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sideAAlterId"),
        pydantic.Field(alias="sideAAlterId", description="Alter ID on side A"),
    ] = None
    """
    Alter ID on side A
    """

    side_b_user_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sideBUserId"),
        pydantic.Field(alias="sideBUserId", description="User ID on side B (if relationship involves a user/system)"),
    ] = None
    """
    User ID on side B (if relationship involves a user/system)
    """

    side_b_alter_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sideBAlterId"),
        pydantic.Field(alias="sideBAlterId", description="Alter ID on side B"),
    ] = None
    """
    Alter ID on side B
    """

    past_life: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="pastLife"),
        pydantic.Field(alias="pastLife", description="Whether this is a past-life relationship"),
    ] = None
    """
    Whether this is a past-life relationship
    """

    created_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
