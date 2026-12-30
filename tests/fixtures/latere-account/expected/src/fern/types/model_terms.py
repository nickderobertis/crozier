

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_terms_retention import ModelTermsRetention
from .price import Price
from .serving_provider import ServingProvider


class ModelTerms(UniversalBaseModel):
    display_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The model's name as a person reads it, such as `DeepSeek V4 Flash` for `deepseek/deepseek-v4-flash`: what a product says when it tells a person which model answered. Absent when the catalog states none; name the model by `name` then.
    """

    name: str = pydantic.Field()
    """
    The model's name, as the request named it.
    """

    omitted: typing.Optional[int] = pydantic.Field(default=None)
    """
    How many serving providers are left out of `served_by`. Present with `retention`.
    """

    price: typing.Optional[Price] = pydantic.Field(default=None)
    """
    The price a request to the model is charged at, so a product can say whether a model that took over a turn costs the same. Absent when the catalog does not hold the model or it carries no price.
    """

    retention: typing.Optional[ModelTermsRetention] = pydantic.Field(default=None)
    """
    `none` when no provider that serves the model keeps a request, `provider` when a request may reach one that keeps it under its own terms. Absent when the terms are not known.
    """

    served_by: typing.Optional[typing.List[ServingProvider]] = pydantic.Field(default=None)
    """
    The providers that serve the model. Present with `retention`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
