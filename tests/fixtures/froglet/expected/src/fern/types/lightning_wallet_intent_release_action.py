

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LightningWalletIntentReleaseAction(UniversalBaseModel):
    """
    Present when the preimage can be released. Provides the path to call.
    """

    endpoint_path: typing.Optional[str] = None
    payment_hash: typing.Optional[str] = None
    expected_result_hash: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
