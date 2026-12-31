

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AffiliateDashboardWallet(UniversalBaseModel):
    pending_cents: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pendingCents"), pydantic.Field(alias="pendingCents")
    ] = None
    available_cents: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="availableCents"), pydantic.Field(alias="availableCents")
    ] = None
    paid_cents: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="paidCents"), pydantic.Field(alias="paidCents")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
