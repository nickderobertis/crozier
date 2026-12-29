

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Organization(UniversalBaseModel):
    code: typing.Optional[str] = None
    can_view_organization_jobs: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canViewOrganizationJobs"),
        pydantic.Field(alias="canViewOrganizationJobs"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
