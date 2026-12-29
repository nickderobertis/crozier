

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .advanced_throttle_policy_info import AdvancedThrottlePolicyInfo


class AdvancedThrottlePolicyList(UniversalBaseModel):
    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of Advanced throttle policies returned.
    """

    list_: typing_extensions.Annotated[
        typing.Optional[typing.List[AdvancedThrottlePolicyInfo]],
        FieldMetadata(alias="list"),
        pydantic.Field(alias="list"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
