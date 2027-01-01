

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class PreviewRuleMatchesResponseMatchesItem(UniversalBaseModel):
    users: typing.List[str] = pydantic.Field()
    """
    Source entities affected by the rule.
    """

    ports: typing.List[str] = pydantic.Field()
    """
    Destinations that can be accessed.
    """

    line_number: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="lineNumber"),
        pydantic.Field(alias="lineNumber", description="The rule's location in the policy file."),
    ]
    """
    The rule's location in the policy file.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
