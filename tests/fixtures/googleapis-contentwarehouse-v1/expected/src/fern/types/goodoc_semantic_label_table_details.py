

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocSemanticLabelTableDetails(UniversalBaseModel):
    """
    If Appearance is TABLE:
    """

    columns: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Columns"), pydantic.Field(alias="Columns")
    ] = None
    rows: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Rows"), pydantic.Field(alias="Rows")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
