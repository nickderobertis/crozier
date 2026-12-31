

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Namespace(UniversalBaseModel):
    """
    The XYZ namespace.
    """

    space: typing.Optional[str] = pydantic.Field(default=None)
    """
    The space ID.
    """

    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The tags for this objects.
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(
            alias="createdAt",
            description="The UNIX Epoch time of when this feature has been created (in milliseconds since 01.01.1970).",
        ),
    ] = None
    """
    The UNIX Epoch time of when this feature has been created (in milliseconds since 01.01.1970).
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(
            alias="updatedAt",
            description="The UNIX Epoch time of when this feature has been last updated (in milliseconds since 01.01.1970).",
        ),
    ] = None
    """
    The UNIX Epoch time of when this feature has been last updated (in milliseconds since 01.01.1970).
    """

    version: typing.Optional[int] = pydantic.Field(default=None)
    """
    The version of the transaction as part of which this feature has been edited the last time.
    """

    author: typing.Optional[str] = pydantic.Field(default=None)
    """
    The author who performed the modification in the Feature's version pointed by 'version'.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
