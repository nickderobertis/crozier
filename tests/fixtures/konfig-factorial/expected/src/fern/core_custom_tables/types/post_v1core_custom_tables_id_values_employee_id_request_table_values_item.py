

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem(UniversalBaseModel):
    id: int = pydantic.Field()
    """
    The id of the table custom field
    """

    value: str = pydantic.Field()
    """
    The value of the custom field
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
