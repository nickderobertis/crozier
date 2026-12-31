

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UpdateCollectionRequestMeta(UniversalBaseModel):
    """
    Metadata of the collection.
    """

    icon: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of a Google Material Design Icon that's assigned to this collection.
    """

    color: typing.Optional[str] = pydantic.Field(default=None)
    """
    Choose the color for the icon assigned to this collection.
    """

    note: typing.Optional[str] = pydantic.Field(default=None)
    """
    A note describing the collection.
    """

    display_template: typing.Optional[str] = pydantic.Field(default=None)
    """
    Text representation of how items from this collection are shown across the system.
    """

    hidden: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the collection is hidden from the navigation in the admin app.
    """

    singleton: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the collection is treated as a single object.
    """

    translation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Key value pairs of how to show this collection's name in different languages in the admin app.
    """

    versioning: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not Content Versioning is enabled for this collection.
    """

    archive_field: typing.Optional[str] = pydantic.Field(default=None)
    """
    What field holds the archive value.
    """

    archive_app_filter: typing.Optional[str] = pydantic.Field(default=None)
    """
    What value to use for "archived" items.
    """

    archive_value: typing.Optional[str] = pydantic.Field(default=None)
    """
    What value to use to "unarchive" items.
    """

    unarchive_value: typing.Optional[str] = pydantic.Field(default=None)
    """
    Whether or not to show the "archived" filter.
    """

    sort_field: typing.Optional[str] = pydantic.Field(default=None)
    """
    The sort field in the collection.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
