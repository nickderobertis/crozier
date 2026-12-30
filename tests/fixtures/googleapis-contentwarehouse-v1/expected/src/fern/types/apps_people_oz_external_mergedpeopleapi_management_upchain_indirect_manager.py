

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiManagementUpchainIndirectManager(UniversalBaseModel):
    email: typing.Optional[str] = None
    person_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="personId"), pydantic.Field(alias="personId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
