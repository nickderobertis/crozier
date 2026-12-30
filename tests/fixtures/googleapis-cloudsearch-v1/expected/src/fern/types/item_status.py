

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .item_status_code import ItemStatusCode
from .processing_error import ProcessingError
from .repository_error import RepositoryError


class ItemStatus(UniversalBaseModel):
    """
    This contains item's status and any errors.
    """

    code: typing.Optional[ItemStatusCode] = pydantic.Field(default=None)
    """
    Status code.
    """

    processing_errors: typing_extensions.Annotated[
        typing.Optional[typing.List[ProcessingError]],
        FieldMetadata(alias="processingErrors"),
        pydantic.Field(alias="processingErrors", description="Error details in case the item is in ERROR state."),
    ] = None
    """
    Error details in case the item is in ERROR state.
    """

    repository_errors: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryError]],
        FieldMetadata(alias="repositoryErrors"),
        pydantic.Field(alias="repositoryErrors", description="Repository error reported by connector."),
    ] = None
    """
    Repository error reported by connector.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
