

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .spam_brain_score import SpamBrainScore


class SpamBrainData(UniversalBaseModel):
    """
    This holds SpamBrain values which will be populated to docjoins & muppet. Proto is copied from spam_brain::SpamBrainData and populated at sitechunked site level (as opposed to the spambrain page classifier score).
    """

    site: typing.Optional[str] = pydantic.Field(default=None)
    """
    Sitechunker site granularity for this result
    """

    versioned_data: typing_extensions.Annotated[
        typing.Optional[typing.List[SpamBrainScore]],
        FieldMetadata(alias="versionedData"),
        pydantic.Field(alias="versionedData", description="Versioned scores of SB classifiers"),
    ] = None
    """
    Versioned scores of SB classifiers
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
