

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ImpressionsUsage(UniversalBaseModel):
    experiment_id: int = pydantic.Field()
    """
    The ID for the experiment.
    """

    experiment_name: str = pydantic.Field()
    """
    The Experiment name to display in the Optimizely app. Whitespaces and other non-alphanumeric characters allowed. Defaults to experiment key if left empty.
    """

    experiment_status: str = pydantic.Field()
    """
    The status of the Experiment.
    """

    impression_count: int = pydantic.Field()
    """
    The Impressions count at experiment level.
    """

    platform: str = pydantic.Field()
    """
    The platform of the Project
    """

    project_id: int = pydantic.Field()
    """
    The ID for the project.
    """

    project_name: str = pydantic.Field()
    """
    The name of the Project.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
