

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SpamBrainScore(UniversalBaseModel):
    """
    Message representing versioned scores
    """

    sb_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="sbScore"),
        pydantic.Field(alias="sbScore", description="The value corresponding to this version."),
    ] = None
    """
    The value corresponding to this version.
    """

    version_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="versionId"),
        pydantic.Field(alias="versionId", description="The version id."),
    ] = None
    """
    The version id.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
