

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Audience(UniversalBaseModel):
    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the Audience has been archived
    """

    conditions: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string defining the targeting rules for an Audience
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time the Audience was initially created
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A short description of the Audience
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier for the Audience
    """

    is_classic: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not Audience is a classic Audience. If true, the Audience is only compatible with classic Experiments. Otherwise, the Audience may be used in Optimizely X Campaigns.
    """

    last_modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The last time the Audience was modified
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the Audience
    """

    project_id: int = pydantic.Field()
    """
    The ID of the Project the Audience was created in
    """

    segmentation: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if the Audience is available for segmentation on the results page (Audiences can only be used for segmentation in Optimizely Classic). Set to False if you intend to use this Audience only in Optimizely X. Note that a maximum of 10 Audiences can have segmentation set to True in any given Optimizely Classic project.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
