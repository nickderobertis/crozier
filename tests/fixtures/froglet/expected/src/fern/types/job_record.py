

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .job_record_status import JobRecordStatus


class JobRecord(UniversalBaseModel):
    """
    Async job record. Status progresses through: `queued` -> `running` -> `succeeded` | `failed`.
    """

    job_id: str = pydantic.Field()
    """
    Hex job identifier.
    """

    idempotency_key: typing.Optional[str] = None
    service_id: str = pydantic.Field()
    """
    Internal service class (`execute_wasm`, `events_query`, etc.).
    """

    kind: str = pydantic.Field()
    """
    Job kind discriminator matching the JobSpec variant (`wasm`, `execution`, `oci_wasm`).
    """

    status: JobRecordStatus
    result: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Present when status is `succeeded`.
    """

    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    Present when status is `failed`.
    """

    created_at: int
    updated_at: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
