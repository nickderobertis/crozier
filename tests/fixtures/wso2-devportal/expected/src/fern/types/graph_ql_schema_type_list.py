

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .graph_ql_schema_type import GraphQlSchemaType


class GraphQlSchemaTypeList(UniversalBaseModel):
    type_list: typing_extensions.Annotated[
        typing.Optional[typing.List[GraphQlSchemaType]],
        FieldMetadata(alias="typeList"),
        pydantic.Field(alias="typeList"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
