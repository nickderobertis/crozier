

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FrozenNativeControlSummary(UniversalBaseModel):
    """
    One exact provider-native value frozen for historical disclosure.
    """

    control_id: str
    option_id: str
    provider_value: str
    display_name: typing.Optional[str] = None
    option_display_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
