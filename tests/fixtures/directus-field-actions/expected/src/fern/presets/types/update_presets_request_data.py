

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_presets_request_data_filters_item import UpdatePresetsRequestDataFiltersItem


class UpdatePresetsRequestData(UniversalBaseModel):
    collection: str = pydantic.Field()
    """
    What collection this collection preset is used for.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name for the bookmark. If this is set, the collection preset will be considered to be a bookmark.
    """

    role: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier of a role in the platform. If user is null, this will be used to apply the collection preset or bookmark for all users in the role.
    """

    search: typing.Optional[str] = pydantic.Field(default=None)
    """
    What the user searched for in search/filter in the header bar.
    """

    filters: typing.Optional[typing.List[UpdatePresetsRequestDataFiltersItem]] = None
    layout: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the view type that is used.
    """

    layout_query: typing.Optional[str] = pydantic.Field(default=None)
    """
    Layout query that's saved per layout type. Controls what data is fetched on load. These follow the same format as the JS SDK parameters.
    """

    layout_options: typing.Optional[str] = pydantic.Field(default=None)
    """
    Options of the views. The properties in here are controlled by the layout.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
