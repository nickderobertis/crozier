

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EvaluationTemplateInput(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    Name of the evaluation template input
    """

    description: str = pydantic.Field()
    """
    Description of the evaluation template input
    """

    params: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Parameters for the evaluation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
