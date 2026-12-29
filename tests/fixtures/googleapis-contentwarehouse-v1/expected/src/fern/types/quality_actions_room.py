

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityActionsRoom(UniversalBaseModel):
    """
    The room in which an alarm or timer resides
    """

    homegraph_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="homegraphId"), pydantic.Field(alias="homegraphId")
    ] = None
    name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
