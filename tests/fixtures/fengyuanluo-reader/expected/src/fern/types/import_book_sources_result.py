

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .import_book_source_item_result import ImportBookSourceItemResult
from .import_remote_error import ImportRemoteError


class ImportBookSourcesResult(UniversalBaseModel):
    added: int
    updated: int
    skipped: int
    failed: int
    items: typing.List[ImportBookSourceItemResult]
    remote_errors: typing_extensions.Annotated[
        typing.Optional[typing.List[ImportRemoteError]],
        FieldMetadata(alias="remoteErrors"),
        pydantic.Field(alias="remoteErrors"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
