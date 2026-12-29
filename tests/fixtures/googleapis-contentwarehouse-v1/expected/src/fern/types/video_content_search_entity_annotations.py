

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchEntityAnnotations(UniversalBaseModel):
    """
    Entity annotations for one of the mids representing an anchor label or a query text.
    """

    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Webref category that this entity belongs to e.g. "/moka/software".
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    The overall confidence that this entity is annotated somewhere in the label.
    """

    is_restricted: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRestricted"),
        pydantic.Field(
            alias="isRestricted", description="Whether or not this entity belongs to a set of blocklisted categories."
        ),
    ] = None
    """
    Whether or not this entity belongs to a set of blocklisted categories.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Webref entity mid.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
