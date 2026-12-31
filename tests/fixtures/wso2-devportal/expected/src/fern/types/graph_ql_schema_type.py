

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GraphQlSchemaType(UniversalBaseModel):
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type found within the GraphQL Schema
    """

    field_list: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="fieldList"),
        pydantic.Field(alias="fieldList", description="Array of fields under current type"),
    ] = None
    """
    Array of fields under current type
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
