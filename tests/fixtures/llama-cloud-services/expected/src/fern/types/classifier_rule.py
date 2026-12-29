

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ClassifierRule(UniversalBaseModel):
    """
    A rule for classifying documents - v0 simplified version.

    This represents a single classification rule that will be applied to documents.
    All rules are content-based and use natural language descriptions.
    """

    type: str = pydantic.Field()
    """
    The document type to assign when this rule matches (e.g., 'invoice', 'receipt', 'contract')
    """

    description: str = pydantic.Field()
    """
    Natural language description of what to classify. Be specific about the content characteristics that identify this document type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
