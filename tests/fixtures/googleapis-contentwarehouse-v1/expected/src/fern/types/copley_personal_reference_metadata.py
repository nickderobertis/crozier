

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .copley_personal_reference import CopleyPersonalReference
from .copley_subreference_metadata import CopleySubreferenceMetadata


class CopleyPersonalReferenceMetadata(UniversalBaseModel):
    """
    General message used to store metadata about references to personal entities, even if those entities cannot be resolved.
    """

    reference_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="referenceScore"),
        pydantic.Field(
            alias="referenceScore",
            description='The strength of the personal reference. For example "my flight" may receive a high reference_score, whereas "the airport" may receive a low score.',
        ),
    ] = None
    """
    The strength of the personal reference. For example "my flight" may receive a high reference_score, whereas "the airport" may receive a low score.
    """

    references: typing.Optional[typing.List[CopleyPersonalReference]] = pydantic.Field(default=None)
    """
    A list of all references made. Empty if no personal references exist. Multiple references can be present when multiple references were made in a single query, or the type of reference was ambiguous.
    """

    subreference_metadata: typing_extensions.Annotated[
        typing.Optional[CopleySubreferenceMetadata],
        FieldMetadata(alias="subreferenceMetadata"),
        pydantic.Field(
            alias="subreferenceMetadata", description="Subreference metadata for all compound references on this span."
        ),
    ] = None
    """
    Subreference metadata for all compound references on this span.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
