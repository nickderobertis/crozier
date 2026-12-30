

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1DeleteDocumentAction(UniversalBaseModel):
    """
    Represents the action responsible for deleting the document.
    """

    enable_hard_delete: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableHardDelete"),
        pydantic.Field(
            alias="enableHardDelete",
            description="Boolean field to select between hard vs soft delete options. Set 'true' for 'hard delete' and 'false' for 'soft delete'.",
        ),
    ] = None
    """
    Boolean field to select between hard vs soft delete options. Set 'true' for 'hard delete' and 'false' for 'soft delete'.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
