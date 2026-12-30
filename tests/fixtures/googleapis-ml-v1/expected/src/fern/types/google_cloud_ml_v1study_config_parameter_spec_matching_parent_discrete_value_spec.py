

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudMlV1StudyConfigParameterSpecMatchingParentDiscreteValueSpec(UniversalBaseModel):
    """
    Represents the spec to match discrete values from parent parameter.
    """

    values: typing.Optional[typing.List[float]] = pydantic.Field(default=None)
    """
    Matches values of the parent parameter with type 'DISCRETE'. All values must exist in `discrete_value_spec` of parent parameter.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
