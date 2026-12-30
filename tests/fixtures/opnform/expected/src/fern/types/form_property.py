

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .form_property_width import FormPropertyWidth


class FormProperty(UniversalBaseModel):
    """
    A single field or layout block within a form.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique identifier for the block.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of block.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The label or name of the field.
    """

    help: typing.Optional[str] = pydantic.Field(default=None)
    """
    Help text displayed with the field.
    """

    hidden: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the field is hidden from view.
    """

    required: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the field is required.
    """

    placeholder: typing.Optional[str] = pydantic.Field(default=None)
    """
    Placeholder text for the input.
    """

    width: typing.Optional[FormPropertyWidth] = pydantic.Field(default=None)
    """
    The width of the block in the form layout.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
