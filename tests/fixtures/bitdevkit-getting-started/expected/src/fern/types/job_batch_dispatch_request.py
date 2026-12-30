

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .job_batch_completion_policy import JobBatchCompletionPolicy
from .job_batch_dispatch_item import JobBatchDispatchItem
from .property_bag import PropertyBag


class JobBatchDispatchRequest(UniversalBaseModel):
    items: typing.Optional[typing.List[JobBatchDispatchItem]] = None
    batch_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="batchId"), pydantic.Field(alias="batchId")
    ] = None
    description: typing.Optional[str] = None
    completion_policy: typing_extensions.Annotated[
        typing.Optional[JobBatchCompletionPolicy],
        FieldMetadata(alias="completionPolicy"),
        pydantic.Field(alias="completionPolicy"),
    ] = None
    correlation_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="correlationId"), pydantic.Field(alias="correlationId")
    ] = None
    causation_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="causationId"), pydantic.Field(alias="causationId")
    ] = None
    idempotency_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="idempotencyKey"), pydantic.Field(alias="idempotencyKey")
    ] = None
    properties: typing.Optional[PropertyBag] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
