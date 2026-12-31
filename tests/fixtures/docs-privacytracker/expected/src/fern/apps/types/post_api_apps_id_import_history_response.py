

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class PostApiAppsIdImportHistoryResponse(UniversalBaseModel):
    imported: typing.Optional[int] = None
    skipped_no_capture: typing.Optional[int] = None
    snapshots_requested: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="snapshotsRequested"), pydantic.Field(alias="snapshotsRequested")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
