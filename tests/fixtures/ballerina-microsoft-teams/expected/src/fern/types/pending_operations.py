

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .pending_operations_pending_content_update import PendingOperationsPendingContentUpdate


class PendingOperations(UniversalBaseModel):
    pending_content_update: typing_extensions.Annotated[
        typing.Optional[PendingOperationsPendingContentUpdate],
        FieldMetadata(alias="pendingContentUpdate"),
        pydantic.Field(
            alias="pendingContentUpdate",
            description="A property that indicates that an operation that might update the binary content of a file is pending completion",
        ),
    ] = None
    """
    A property that indicates that an operation that might update the binary content of a file is pending completion
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
