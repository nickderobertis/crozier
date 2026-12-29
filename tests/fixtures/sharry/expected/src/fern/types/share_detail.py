

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .share_file import ShareFile
from .share_publish import SharePublish


class ShareDetail(UniversalBaseModel):
    """
    Details about a single share.
    """

    id: str = pydantic.Field()
    """
    The (private) id of the share.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    An optional name.
    """

    alias_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="aliasId"),
        pydantic.Field(
            alias="aliasId",
            description="If the share was created via an alias page and that alias\nstill exists, its id is given.",
        ),
    ] = None
    """
    If the share was created via an alias page and that alias
    still exists, its id is given.
    """

    alias_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="aliasName"),
        pydantic.Field(
            alias="aliasName",
            description="If the share was created via an alias page, this is the\nname of that alias. Even if the alias doesn't exist\nanymore, the name is kept.",
        ),
    ] = None
    """
    If the share was created via an alias page, this is the
    name of that alias. Even if the alias doesn't exist
    anymore, the name is kept.
    """

    validity: int = pydantic.Field()
    """
    The validity duration in milliseconds.
    """

    max_views: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="maxViews"),
        pydantic.Field(
            alias="maxViews", description="How many times public shares can be viewed until they are\nclosed."
        ),
    ]
    """
    How many times public shares can be viewed until they are
    closed.
    """

    password: bool = pydantic.Field()
    """
    An optional password for protecting the share with a
    second secret (the publish-id being the first).
    """

    description_raw: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="descriptionRaw"),
        pydantic.Field(
            alias="descriptionRaw",
            description="The *raw* description as given by the user. Descriptions\nare processed by the server as mustache templates. This\ncontains the template as is.",
        ),
    ] = None
    """
    The *raw* description as given by the user. Descriptions
    are processed by the server as mustache templates. This
    contains the template as is.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description rendered as mustache template. The
    mustache template may refer to the attached files.
    """

    created: int = pydantic.Field()
    """
    When the share has been created.
    """

    publish_info: typing_extensions.Annotated[
        typing.Optional[SharePublish], FieldMetadata(alias="publishInfo"), pydantic.Field(alias="publishInfo")
    ] = None
    files: typing.List[ShareFile]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
