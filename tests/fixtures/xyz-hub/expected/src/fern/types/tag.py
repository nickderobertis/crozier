

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Tag(UniversalBaseModel):
    """
    A tag which points to a version of the space.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The tag ID.
    """

    space_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="spaceId"),
        pydantic.Field(alias="spaceId", description="The space ID for which the tag is registered."),
    ] = None
    """
    The space ID for which the tag is registered.
    """

    version: typing.Optional[int] = pydantic.Field(default=None)
    """
    The referenced version.
    """

    system: typing.Optional[bool] = pydantic.Field(default=None)
    """
    The flag indicating the tag is a system tag and cannot be modified or deleted.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description of the tag, must be less than 255 characters.
    """

    author: typing.Optional[str] = pydantic.Field(default=None)
    """
    The author of the tag.
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="The timestamp of creation of the tag in millis."),
    ] = None
    """
    The timestamp of creation of the tag in millis.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
