

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .property_bag import PropertyBag


class JobDispatchOptions(UniversalBaseModel):
    trigger_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="triggerName"), pydantic.Field(alias="triggerName")
    ] = None
    correlation_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="correlationId"), pydantic.Field(alias="correlationId")
    ] = None
    idempotency_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="idempotencyKey"), pydantic.Field(alias="idempotencyKey")
    ] = None
    properties: typing.Optional[PropertyBag] = None
    durable: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
