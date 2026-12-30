

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .apps_people_oz_external_mergedpeopleapi_field_acl_acl_entry_role import (
    AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryRole,
)
from .apps_people_oz_external_mergedpeopleapi_field_acl_acl_entry_scope import (
    AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScope,
)


class AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntry(UniversalBaseModel):
    role: typing.Optional[AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryRole] = None
    scope: typing.Optional[AppsPeopleOzExternalMergedpeopleapiFieldAclAclEntryScope] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
