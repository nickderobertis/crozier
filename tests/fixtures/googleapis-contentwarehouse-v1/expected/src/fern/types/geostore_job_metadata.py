

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_job_related_category import GeostoreJobRelatedCategory


class GeostoreJobMetadata(UniversalBaseModel):
    duration: typing.Optional[str] = pydantic.Field(default=None)
    """
    Describes how much time the service is going to take, e.g. how long it takes to do a haircut. Value of seconds must be from +60 (1 min) to +31,536,000 (365 days) inclusive. Value of nanos must be zero.
    """

    job_related_categories: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreJobRelatedCategory]],
        FieldMetadata(alias="jobRelatedCategories"),
        pydantic.Field(
            alias="jobRelatedCategories",
            description="Represents the name of a potential grouping of items. For TYPE_JOB, this is the category names of the categories that a user picked this job type from at the time of input.",
        ),
    ] = None
    """
    Represents the name of a potential grouping of items. For TYPE_JOB, this is the category names of the categories that a user picked this job type from at the time of input.
    """

    job_type_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jobTypeId"),
        pydantic.Field(
            alias="jobTypeId",
            description='Unique identifier for a job. This is required for standard jobs and blank for free-form jobs. Job type ids are prefixed with "job_type_id:". Notice this is a unique string representation of a job across languages. E.g., “job_type_id:air_duct_repair”. The existence of a job_type_id means the job type is a standard one, and has a corresponding entry in the Standard Jobs Taxonomy.',
        ),
    ] = None
    """
    Unique identifier for a job. This is required for standard jobs and blank for free-form jobs. Job type ids are prefixed with "job_type_id:". Notice this is a unique string representation of a job across languages. E.g., “job_type_id:air_duct_repair”. The existence of a job_type_id means the job type is a standard one, and has a corresponding entry in the Standard Jobs Taxonomy.
    """

    job_type_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jobTypeMid"),
        pydantic.Field(
            alias="jobTypeMid",
            description='Represents the MID corresponding to the job_category entity in the Knowledge Graph. For example, job_type_id="job_type_id:install_faucet", job_type_mid="/g/11hzzxjv3f". ',
        ),
    ] = None
    """
    Represents the MID corresponding to the job_category entity in the Knowledge Graph. For example, job_type_id="job_type_id:install_faucet", job_type_mid="/g/11hzzxjv3f". 
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
