

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SharePublish(UniversalBaseModel):
    """
    Information about a published share.
    """

    id: str = pydantic.Field()
    """
    The public id of the share.
    """

    enabled: bool = pydantic.Field()
    """
    Whether the public share is enabled. If a share is
    unpublished, this data is still there, but the `enabled`
    flag is set to false. This allows to re-publish it using
    the same id thus keeping published links stable.
    """

    views: int = pydantic.Field()
    """
    How many times the public share was accessed.
    """

    publish_date: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="publishDate"),
        pydantic.Field(alias="publishDate", description="When the share was published."),
    ]
    """
    When the share was published.
    """

    publish_until: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="publishUntil"),
        pydantic.Field(
            alias="publishUntil",
            description="End date of the public share. After this point in time the\npublic share will not be available anymore.",
        ),
    ]
    """
    End date of the public share. After this point in time the
    public share will not be available anymore.
    """

    expired: bool = pydantic.Field()
    """
    Whether this share is expired. That is, `publishUntil` is
    before *now*. This is kind of redundant, but saves clients
    from syncing clocks with the server.
    """

    last_access: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastAccess"),
        pydantic.Field(alias="lastAccess", description="The last time the public share has been accessed."),
    ] = None
    """
    The last time the public share has been accessed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
