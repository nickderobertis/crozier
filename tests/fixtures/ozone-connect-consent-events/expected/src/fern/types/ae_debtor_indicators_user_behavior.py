

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_debtor_indicators_user_behavior_scroll_behavior import AeDebtorIndicatorsUserBehaviorScrollBehavior


class AeDebtorIndicatorsUserBehavior(UniversalBaseModel):
    """
    User behavior indicators
    """

    scroll_behavior: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsUserBehaviorScrollBehavior],
        FieldMetadata(alias="ScrollBehavior"),
        pydantic.Field(alias="ScrollBehavior"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
