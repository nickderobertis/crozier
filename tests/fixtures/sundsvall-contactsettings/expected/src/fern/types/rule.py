

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .operator import Operator


class Rule(UniversalBaseModel):
    """
    Rule model.

    Here are some rule examples.

    A rule that mathches everything. The MATCH_ALL_RULE:
    {
    "attributeName": "*",
    "operator": "EQUALS",
    "attributeValue": "*"
    }

    A rule that matches a single attribute:
    {
    "attributeName": "someAttributeName",
    "operator": "EQUALS",
    "attributeValue": "theValue"
    }

    A rule that matches everything but a single attribute (i.e. a negation of the rule above):
    {
    "attributeName": "someAttributeName",
    "operator": "NOT_EQUALS",
    "attributeValue": "theValue"
    }
    """

    attribute_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="attributeName"),
        pydantic.Field(alias="attributeName", description="The attribute name to apply the filter rule on"),
    ]
    """
    The attribute name to apply the filter rule on
    """

    operator: Operator = pydantic.Field()
    """
    The rule operator
    """

    attribute_value: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="attributeValue"),
        pydantic.Field(alias="attributeValue", description="The attribute value to apply the filter rule on"),
    ]
    """
    The attribute value to apply the filter rule on
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
