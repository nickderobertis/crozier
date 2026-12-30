

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefKgCollection(UniversalBaseModel):
    """
    See go/kg-collections
    """

    debug_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="debugId"),
        pydantic.Field(
            alias="debugId",
            description="A human friendly identifier (collection hrid). NOTE: The field name is a misnomer, this is the preferred field to use in production.",
        ),
    ] = None
    """
    A human friendly identifier (collection hrid). NOTE: The field name is a misnomer, this is the preferred field to use in production.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Identifier of the collection, usually a MID (/m/xyz or /g/zyw). NOTE: In most cases, this is not the id that should be used, debug_id is the preferred identifier. The main reason is the this is not a stable id (mid for collection sometimes shift around).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
