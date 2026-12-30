

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SwitchModelAttribute(UniversalBaseModel):
    """
    a map of extra attributes: string-string (single)
    """

    attribute_key: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="attribute-key"),
        pydantic.Field(alias="attribute-key", description="the key in a map of attributes"),
    ]
    """
    the key in a map of attributes
    """

    value: str = pydantic.Field()
    """
    the value of attribute-key
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
