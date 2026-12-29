

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .action import Action
from .variation_update_status import VariationUpdateStatus


class VariationUpdate(UniversalBaseModel):
    actions: typing.Optional[typing.List[Action]] = pydantic.Field(default=None)
    """
    A collection of changes to run for each page in an experiment. Only applicable to Optimizely X Web.
    """

    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the variation is archived
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A description for the variation.
    """

    feature_enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    For Feature Tests, indicates if the feature should be enabled for the variation
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique string identifier for this variation within the Experiment. Only applicable for Full Stack and Mobile projects.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the variation. Required for Web Experiments and Personalization experiences. Not required for Full Stack Experiments.
    """

    status: typing.Optional[VariationUpdateStatus] = pydantic.Field(default=None)
    """
    Current status of the variation
    """

    variable_values: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    For Feature Tests, the variable values for the variation represented as a map of Variable keys to their values.
    """

    variation_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An immutable unique identifier for the variation. Required to update an existing variation.
    """

    weight: int = pydantic.Field()
    """
    The percentage of your visitors that should see this variation, measured in basis points. 100 basis points = 1% traffic. Variation weights must add up to 10000.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
