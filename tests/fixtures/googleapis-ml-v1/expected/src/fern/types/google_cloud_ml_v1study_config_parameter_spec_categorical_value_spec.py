

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudMlV1StudyConfigParameterSpecCategoricalValueSpec(UniversalBaseModel):
    values: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Must be specified if type is `CATEGORICAL`. The list of possible categories.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
