

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WebAppScopeRule(UniversalBaseModel):
    in_scope: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="inScope"),
        pydantic.Field(
            alias="inScope",
            description="Defines whether the pattern describes an out of scope or in scope URLs of the web application.",
        ),
    ]
    """
    Defines whether the pattern describes an out of scope or in scope URLs of the web application.
    """

    rule: str = pydantic.Field()
    """
    Contains a pattern for web application URLs
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
