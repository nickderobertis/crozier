

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RecipeResponseModel(UniversalBaseModel):
    id: str
    name: str
    description: str
    tags: typing.List[str]
    categories: typing.List[str]
    datasets: typing.List[str]
    prompt_templates: typing.List[str]
    metrics: typing.List[str]
    attack_modules: typing.List[str]
    grading_scale: typing.Dict[str, typing.List[int]]
    stats: typing.Optional[typing.Dict[str, typing.Any]] = None
    total_prompt_in_recipe: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
