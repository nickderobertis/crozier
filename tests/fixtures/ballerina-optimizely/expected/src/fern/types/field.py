

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .field_field_type import FieldFieldType
from .options import Options


class Field(UniversalBaseModel):
    api_name: str = pydantic.Field()
    """
    The API name of the field
    """

    default_value: str = pydantic.Field()
    """
    A string in JSON format that corresponds to the default_value of the field
    """

    field_type: FieldFieldType = pydantic.Field()
    """
    The type of the field
    """

    label: str = pydantic.Field()
    """
    The label of the field
    """

    options: typing.Optional[Options] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
