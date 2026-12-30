

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_management_upchain_indirect_manager import (
    AppsPeopleOzExternalMergedpeopleapiManagementUpchainIndirectManager,
)
from .apps_people_oz_external_mergedpeopleapi_management_upchain_status import (
    AppsPeopleOzExternalMergedpeopleapiManagementUpchainStatus,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiManagementUpchain(UniversalBaseModel):
    indirect_manager: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiManagementUpchainIndirectManager]],
        FieldMetadata(alias="indirectManager"),
        pydantic.Field(
            alias="indirectManager",
            description='List of managers in the chain. If user has manager email "abc@google.com" and manager\'s manager has email "xyz@google.com" then the list will be: [0]: { email: "abc@google.com" } [1]: { email: "xyz@google.com" }',
        ),
    ] = None
    """
    List of managers in the chain. If user has manager email "abc@google.com" and manager's manager has email "xyz@google.com" then the list will be: [0]: { email: "abc@google.com" } [1]: { email: "xyz@google.com" }
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    status: typing.Optional[AppsPeopleOzExternalMergedpeopleapiManagementUpchainStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
