

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HaConfigurationsAutocompleteDataItem(UniversalBaseModel):
    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The value to use
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Display label
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Help text for the option
    """

    is_keyword: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this is a keyword option
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of the value (e.g., variable)
    """

    variable_value: typing.Optional[str] = pydantic.Field(default=None)
    """
    Variable value if type is variable
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Additional identifier for the option
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
