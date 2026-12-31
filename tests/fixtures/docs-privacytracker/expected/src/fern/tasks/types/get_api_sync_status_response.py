

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_sync_status_response_cadence import GetApiSyncStatusResponseCadence


class GetApiSyncStatusResponse(UniversalBaseModel):
    is_due: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isDue"), pydantic.Field(alias="isDue")
    ] = None
    last_run_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lastRunAt"), pydantic.Field(alias="lastRunAt")
    ] = None
    next_run_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="nextRunAt"), pydantic.Field(alias="nextRunAt")
    ] = None
    cadence: typing.Optional[GetApiSyncStatusResponseCadence] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
