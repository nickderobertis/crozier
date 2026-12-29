

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .part_media_resolution_level import PartMediaResolutionLevel


class PartMediaResolution(UniversalBaseModel):
    """
    Media resolution for the input media.
    """

    level: typing.Optional[PartMediaResolutionLevel] = pydantic.Field(default=None)
    """
    The tokenization quality used for given media.
        
    """

    num_tokens: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numTokens"),
        pydantic.Field(
            alias="numTokens", description="Specifies the required sequence length for media tokenization.\n    "
        ),
    ] = None
    """
    Specifies the required sequence length for media tokenization.
        
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
