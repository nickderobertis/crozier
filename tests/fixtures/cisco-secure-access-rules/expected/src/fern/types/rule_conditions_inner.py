

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .attribute_name import AttributeName
from .attribute_operator import AttributeOperator
from .attribute_value import AttributeValue


class RuleConditionsInner(UniversalBaseModel):
    """
    The attributes created on the rule. The conditions include the name of the attribute, the value of the attribute, and the operator
    that is applied to the rule condition.
    """

    attribute_name: typing_extensions.Annotated[
        typing.Optional[AttributeName], FieldMetadata(alias="attributeName"), pydantic.Field(alias="attributeName")
    ] = None
    attribute_value: typing_extensions.Annotated[
        typing.Optional[AttributeValue], FieldMetadata(alias="attributeValue"), pydantic.Field(alias="attributeValue")
    ] = None
    attribute_operator: typing_extensions.Annotated[
        typing.Optional[AttributeOperator],
        FieldMetadata(alias="attributeOperator"),
        pydantic.Field(alias="attributeOperator"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
