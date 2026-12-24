

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .link_type import LinkType


class SocialLinkModel(UniversalBaseModel):
    """
    Model for a Social Link.
    """

    link_type: typing_extensions.Annotated[
        typing.Optional[LinkType],
        FieldMetadata(alias="linkType"),
        pydantic.Field(alias="linkType", description="Gets or sets the link type."),
    ] = None
    """
    Gets or sets the link type.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gets or sets the Url.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gets or sets the title.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
