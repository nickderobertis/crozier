

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DatasetStats(UniversalBaseModel):
    """
    Dataset statistics schema.

    Provides aggregate statistics about datasets in the system
    for dashboard and reporting purposes.

    Attributes:
        total_datasets: Total number of datasets in the system
        completed_datasets: Number of successfully completed datasets
        processing_datasets: Number of currently processing datasets
        failed_datasets: Number of failed datasets
        total_images: Total number of images collected across all datasets
    """

    total_datasets: int = pydantic.Field()
    """
    Total number of datasets in the system
    """

    completed_datasets: int = pydantic.Field()
    """
    Number of successfully completed datasets
    """

    processing_datasets: int = pydantic.Field()
    """
    Number of currently processing datasets
    """

    failed_datasets: int = pydantic.Field()
    """
    Number of failed datasets
    """

    total_images: int = pydantic.Field()
    """
    Total number of images collected across all datasets
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
