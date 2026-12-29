

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudMlV1StudyConfigParameterSpecMatchingParentCategoricalValueSpec(UniversalBaseModel):
    """
    Represents the spec to match categorical values from parent parameter.
    """

    values: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Matches values of the parent parameter with type 'CATEGORICAL'. All values must exist in `categorical_value_spec` of parent parameter.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
