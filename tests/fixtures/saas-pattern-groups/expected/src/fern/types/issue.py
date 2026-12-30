

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .issue_tag import IssueTag
from .property_key import PropertyKey


class Issue(UniversalBaseModel):
    """
    Represents an error encountered while parsing a value to match the schema
    """

    tag: typing_extensions.Annotated[
        IssueTag,
        FieldMetadata(alias="_tag"),
        pydantic.Field(alias="_tag", description="The tag identifying the type of parse issue"),
    ]
    """
    The tag identifying the type of parse issue
    """

    path: typing.List[PropertyKey] = pydantic.Field()
    """
    The path to the property where the issue occurred
    """

    message: str = pydantic.Field()
    """
    A descriptive message explaining the issue
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
