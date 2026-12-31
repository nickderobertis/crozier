

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .multivariate_option_values_value import MultivariateOptionValuesValue


class MultivariateOptionValues(UniversalBaseModel):
    value: typing.Optional[MultivariateOptionValuesValue] = pydantic.Field(default=None)
    """
    Given the *incoming* primitive data, return the value for this field
    that should be validated and transformed to a native value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
