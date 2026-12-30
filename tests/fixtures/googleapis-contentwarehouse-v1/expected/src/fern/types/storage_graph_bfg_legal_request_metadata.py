

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class StorageGraphBfgLegalRequestMetadata(UniversalBaseModel):
    bug_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bugId"),
        pydantic.Field(
            alias="bugId", description="The buganizer ID associated with this legal request. This is required."
        ),
    ] = None
    """
    The buganizer ID associated with this legal request. This is required.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
