

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VendingConsumerProtoTrustedGenomeEntity(UniversalBaseModel):
    """
    Proto message containing the id, localized title, score, and hierarchy level of a trusted genome entity. Next ID: 12
    """

    category_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="categoryId"),
        pydantic.Field(
            alias="categoryId",
            description="The category id matching this trusted genome entity. e.g. Action tag with id /m/025zzc matches category of id GAME_ACTION",
        ),
    ] = None
    """
    The category id matching this trusted genome entity. e.g. Action tag with id /m/025zzc matches category of id GAME_ACTION
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The identifier of a play trusted genome entity. Required.
    """

    is_localized: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLocalized"),
        pydantic.Field(
            alias="isLocalized", description="Indicate whether the trusted genome entity has localized title."
        ),
    ] = None
    """
    Indicate whether the trusted genome entity has localized title.
    """

    level: typing.Optional[int] = pydantic.Field(default=None)
    """
    The level of the entity. E.g. in hierarchy like Action -> Platformer > Endless Runner. Action is level 1, Platformer is level 2 and Endless Runner is level 3. Currently, only APP_TAXONOMY and GAME_TAXONOMY type may have the levels. For entity that does not have hierarchy, its level is 1. Required.
    """

    predicate_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="predicateName"),
        pydantic.Field(
            alias="predicateName", description="The name of the relation between the app and the entity. Required."
        ),
    ] = None
    """
    The name of the relation between the app and the entity. Required.
    """

    query_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="queryText"),
        pydantic.Field(
            alias="queryText",
            description="The localized query string for this trusted genome entity. This query will be used when we want to bring users to SERP on click.",
        ),
    ] = None
    """
    The localized query string for this trusted genome entity. This query will be used when we want to bring users to SERP on click.
    """

    recs_topic_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="recsTopicId"),
        pydantic.Field(
            alias="recsTopicId",
            description="The corresponding recs topics created from the trusted genome entity if available.",
        ),
    ] = None
    """
    The corresponding recs topics created from the trusted genome entity if available.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    The confidence score of the entity to the app.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The localized title. Required.
    """

    user_visible: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="userVisible"),
        pydantic.Field(
            alias="userVisible",
            description="This boolean is used to decide whether this entity will be shown on user-facing features in the Store or not.",
        ),
    ] = None
    """
    This boolean is used to decide whether this entity will be shown on user-facing features in the Store or not.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
