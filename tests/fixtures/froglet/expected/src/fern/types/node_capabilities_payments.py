

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NodeCapabilitiesPayments(UniversalBaseModel):
    backend: typing.Optional[str] = None
    verifier_mode: typing.Optional[str] = None
    accepted_payment_methods: typing.Optional[typing.List[str]] = None
    reservations: typing.Optional[bool] = None
    receipts: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
