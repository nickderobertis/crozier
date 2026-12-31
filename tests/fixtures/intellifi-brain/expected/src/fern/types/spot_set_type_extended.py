

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .spot_set_type_extended_operator import SpotSetTypeExtendedOperator
from .spot_set_type_extended_type import SpotSetTypeExtendedType
from .spot_set_type_extended_value import SpotSetTypeExtendedValue


class SpotSetTypeExtended(UniversalBaseModel):
    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Extended data property key
    """

    operator: typing.Optional[SpotSetTypeExtendedOperator] = pydantic.Field(default=None)
    """
    Operator
    """

    type: typing.Optional[SpotSetTypeExtendedType] = pydantic.Field(default=None)
    """
    Spot set type `extended`; Items that have the extended property (key) and match the requirement for value using the specified operator, as specified by this set
    """

    value: typing.Optional[SpotSetTypeExtendedValue] = pydantic.Field(default=None)
    """
    Extended data property value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
