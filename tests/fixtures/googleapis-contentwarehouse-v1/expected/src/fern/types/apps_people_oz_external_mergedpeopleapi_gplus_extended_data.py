

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_gplus_extended_data_content_restriction import (
    AppsPeopleOzExternalMergedpeopleapiGplusExtendedDataContentRestriction,
)


class AppsPeopleOzExternalMergedpeopleapiGplusExtendedData(UniversalBaseModel):
    content_restriction: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiGplusExtendedDataContentRestriction],
        FieldMetadata(alias="contentRestriction"),
        pydantic.Field(alias="contentRestriction"),
    ] = None
    is_enterprise_user: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isEnterpriseUser"),
        pydantic.Field(
            alias="isEnterpriseUser", description="Equivalent to having the DASHER_POLICY bit in the REGISTERED state."
        ),
    ] = None
    """
    Equivalent to having the DASHER_POLICY bit in the REGISTERED state.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
