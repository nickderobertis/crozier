

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefNameDebugInfoCandidateInfo(UniversalBaseModel):
    """
    Collects signals from one query and one candidate. Next available tag: 9
    """

    is_matchless_result_context: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMatchlessResultContext"),
        pydantic.Field(
            alias="isMatchlessResultContext",
            description="Whether the entity is purely from strong result entities, and is matchless in query annotation.",
        ),
    ] = None
    """
    Whether the entity is purely from strong result entities, and is matchless in query annotation.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Mid of the candidate entity or empty string for the full world.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Debug name of the entity (not usually populated).
    """

    result_entity_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="resultEntityScore"), pydantic.Field(alias="resultEntityScore")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
