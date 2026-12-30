

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .variation import Variation


class Section(UniversalBaseModel):
    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the Section has been archived
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A short description of this Section
    """

    experiment_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID of the Multivariate Test this Section belongs to
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID of this Section
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of this Section
    """

    project_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID of the project that this Section belongs to
    """

    variations: typing.List[Variation]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
