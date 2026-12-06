

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .json_ld_context import JsonLdContext
from .office_headline import OfficeHeadline


class OfficeHeadlineCollection(UniversalBaseModel):
    context: typing_extensions.Annotated[
        JsonLdContext, FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ]
    graph: typing_extensions.Annotated[
        typing.List[OfficeHeadline], FieldMetadata(alias="@graph"), pydantic.Field(alias="@graph")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
