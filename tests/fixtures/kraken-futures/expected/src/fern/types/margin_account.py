

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .margin_account_auxiliary import MarginAccountAuxiliary
from .margin_account_margin_requirements import MarginAccountMarginRequirements
from .margin_account_trigger_estimates import MarginAccountTriggerEstimates
from .margin_account_type import MarginAccountType


class MarginAccount(UniversalBaseModel):
    type: typing.Optional[MarginAccountType] = pydantic.Field(default=None)
    """
    The type of the account (always marginAccount).
    """

    currency: typing.Optional[str] = pydantic.Field(default=None)
    """
    The currency of the account.
    """

    balances: typing.Optional[typing.Dict[str, float]] = pydantic.Field(default=None)
    """
    A structure containing account balances.
    """

    auxiliary: typing.Optional[MarginAccountAuxiliary] = pydantic.Field(default=None)
    """
    A structure containing auxiliary account information.
    """

    margin_requirements: typing_extensions.Annotated[
        typing.Optional[MarginAccountMarginRequirements],
        FieldMetadata(alias="marginRequirements"),
        pydantic.Field(
            alias="marginRequirements", description="A structure containing the account's margin requirements."
        ),
    ] = None
    """
    A structure containing the account's margin requirements.
    """

    trigger_estimates: typing_extensions.Annotated[
        typing.Optional[MarginAccountTriggerEstimates],
        FieldMetadata(alias="triggerEstimates"),
        pydantic.Field(
            alias="triggerEstimates", description="A structure containing the account's margin trigger estimates."
        ),
    ] = None
    """
    A structure containing the account's margin trigger estimates.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
