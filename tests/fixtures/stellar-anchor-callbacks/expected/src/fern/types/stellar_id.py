

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StellarId(UniversalBaseModel):
    """
    StellarId's are objects that identify end-users and SEP-31 Sending Anchors, but not SEP-31 Receiving Anchors.

    For a SEP-12 customer, the `id` field should be sufficient to fully identify the customer in the business' Backend.

    For a SEP-31 Sending Anchor, the `account` and `memo` fields should be used.

    For a SEP-6 or SEP-24 Anchor, the `account` and `memo` fields should be used.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The `id` of the customer registered through SEP-12.
    """

    account: typing.Optional[str] = pydantic.Field(default=None)
    """
    Either the Stellar account or Muxed account address of the on-chain entity.
    """

    memo: typing.Optional[str] = pydantic.Field(default=None)
    """
    The memo value identifying a customer with a shared account, where the shared account is `account`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
