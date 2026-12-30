

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class BulkDeleteLinksResponse(UniversalBaseModel):
    deleted_count: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="deletedCount"),
        pydantic.Field(alias="deletedCount", description="The number of links deleted."),
    ]
    """
    The number of links deleted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
