

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_scam_neighbor_selection_override import ResearchScamNeighborSelectionOverride


class ResearchScamQueryMetadata(UniversalBaseModel):
    """
    Metadata to encode query-specific information. This may include NeighborSelectionOverride, pre-computed query tokenization, etc..
    """

    neighbor_selection_override: typing_extensions.Annotated[
        typing.Optional[ResearchScamNeighborSelectionOverride],
        FieldMetadata(alias="neighborSelectionOverride"),
        pydantic.Field(alias="neighborSelectionOverride"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
