

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dataform_fields_item_value import DataformFieldsItemValue


class DataformFieldsItem(UniversalBaseModel):
    """
    Form field
    """

    value: typing.Optional[DataformFieldsItemValue] = pydantic.Field(default=None)
    """
    Field value
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of form field
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Descriptive label for the field
    """

    desc: typing.Optional[str] = pydantic.Field(default=None)
    """
    Longer description, i.e. that would go in a tooltip
    """

    required: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the field must be included in the form
    """

    var: typing.Optional[str] = pydantic.Field(default=None)
    """
    Internal name of the field
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
