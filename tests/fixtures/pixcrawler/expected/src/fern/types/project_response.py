

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ProjectResponse(UniversalBaseModel):
    """
    Schema for project response.
    """

    name: str = pydantic.Field()
    """
    Project name
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Project description
    """

    id: int = pydantic.Field()
    """
    Project ID
    """

    user_id: str = pydantic.Field()
    """
    User ID
    """

    status: str = pydantic.Field()
    """
    Project status
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Creation timestamp
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    Last update timestamp
    """

    dataset_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of datasets
    """

    image_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total images in project
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
