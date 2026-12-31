

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_autocomplete_data_item import HaConfigurationsAutocompleteDataItem


class HaConfigurationsAutocomplete(UniversalBaseModel):
    """
    Autocomplete response for HA configuration fields
    """

    data: typing.Optional[typing.List[HaConfigurationsAutocompleteDataItem]] = pydantic.Field(default=None)
    """
    List of autocomplete options
    """

    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum number of results per page
    """

    offset: typing.Optional[int] = pydantic.Field(default=None)
    """
    Offset into the list of results
    """

    total: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total number of results available
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
