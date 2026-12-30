

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GraphRegisteredTableRequest(UniversalBaseModel):
    columns: typing.Optional[typing.List[str]] = None
    id_column: typing.Optional[str] = pydantic.Field(default=None)
    """
    Legacy input alias for a single id_columns value.
    """

    id_columns: typing.Optional[typing.List[str]] = None
    schema_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="schema"), pydantic.Field(alias="schema")
    ] = None
    table: str
    tenant_column: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
