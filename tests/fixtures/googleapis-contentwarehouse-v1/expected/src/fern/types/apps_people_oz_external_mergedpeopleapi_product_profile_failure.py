

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_product_profile_failure_failure_type import (
    AppsPeopleOzExternalMergedpeopleapiProductProfileFailureFailureType,
)


class AppsPeopleOzExternalMergedpeopleapiProductProfileFailure(UniversalBaseModel):
    """
    Product profiles failure type: the status of the rpc to fetch the product profile.
    """

    failure_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiProductProfileFailureFailureType],
        FieldMetadata(alias="failureType"),
        pydantic.Field(alias="failureType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
