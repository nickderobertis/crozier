

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CreateRelationshipRequest(UniversalBaseModel):
    relation_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="relationType"),
        pydantic.Field(alias="relationType", description="Type of relationship"),
    ]
    """
    Type of relationship
    """

    side_a_user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sideAUserId"), pydantic.Field(alias="sideAUserId")
    ] = None
    side_a_alter_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sideAAlterId"), pydantic.Field(alias="sideAAlterId")
    ] = None
    side_b_user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sideBUserId"), pydantic.Field(alias="sideBUserId")
    ] = None
    side_b_alter_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sideBAlterId"), pydantic.Field(alias="sideBAlterId")
    ] = None
    past_life: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="pastLife"), pydantic.Field(alias="pastLife")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
