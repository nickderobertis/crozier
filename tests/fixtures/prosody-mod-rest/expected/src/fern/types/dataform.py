

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dataform_fields_item import DataformFieldsItem
from .dataform_type import DataformType


class Dataform(UniversalBaseModel):
    """
    Data form
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title of the form
    """

    fields: typing.Optional[typing.List[DataformFieldsItem]] = None
    type: typing.Optional[DataformType] = None
    instructions: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
