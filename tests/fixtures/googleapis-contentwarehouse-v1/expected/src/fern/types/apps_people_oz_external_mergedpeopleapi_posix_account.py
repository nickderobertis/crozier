

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .apps_people_oz_external_mergedpeopleapi_posix_account_account_namespace import (
    AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountNamespace,
)
from .apps_people_oz_external_mergedpeopleapi_posix_account_account_type import (
    AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountType,
)
from .apps_people_oz_external_mergedpeopleapi_posix_account_operating_system_type import (
    AppsPeopleOzExternalMergedpeopleapiPosixAccountOperatingSystemType,
)


class AppsPeopleOzExternalMergedpeopleapiPosixAccount(UniversalBaseModel):
    """
    Custom field that represents POSIX account information. Description of the field family: go/fbs-posix. If account has non-empty Username or Uid we will enforce global uniqueness of (AccountNamespace, CustomerKey, SystemId, Uid) and (AccountNamespace, CustomerKey, SystemId, Username) tuples to ensure there are no duplicates.
    """

    account_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountId"),
        pydantic.Field(
            alias="accountId",
            description="The user visible value is used to distinguish identical posix account fields with different customer key values.",
        ),
    ] = None
    """
    The user visible value is used to distinguish identical posix account fields with different customer key values.
    """

    account_namespace: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountNamespace],
        FieldMetadata(alias="accountNamespace"),
        pydantic.Field(
            alias="accountNamespace",
            description="Value indicates the uniqueness namespace that applies to the POSIX information. The value is included in all POSIX account uniqueness indices. The indexing prevents two accounts within the same customer from having the same username. Namespacing allows Windows and Linux users to share the same username.",
        ),
    ] = None
    """
    Value indicates the uniqueness namespace that applies to the POSIX information. The value is included in all POSIX account uniqueness indices. The indexing prevents two accounts within the same customer from having the same username. Namespacing allows Windows and Linux users to share the same username.
    """

    account_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPosixAccountAccountType],
        FieldMetadata(alias="accountType"),
        pydantic.Field(
            alias="accountType",
            description="Value indicates whether the POSIX information is associated with a non-human entity and the validation logic to apply during PosixAccount mutation.",
        ),
    ] = None
    """
    Value indicates whether the POSIX information is associated with a non-human entity and the validation logic to apply during PosixAccount mutation.
    """

    customer_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="customerKey"),
        pydantic.Field(
            alias="customerKey",
            description="The customer associated with the POSIX identity. If the user is already associated with a G Suite Customer, this field has the same value as http://google3/ccc/hosted/policies/settings/dthree_customer_info.proto",
        ),
    ] = None
    """
    The customer associated with the POSIX identity. If the user is already associated with a G Suite Customer, this field has the same value as http://google3/ccc/hosted/policies/settings/dthree_customer_info.proto
    """

    fingerprint: typing.Optional[str] = pydantic.Field(default=None)
    """
    The value is automatically set to a SHA-256 fingerprint of the POSIX account. A fingerprint should uniquely identify a POSIX account entry.
    """

    gecos: typing.Optional[str] = pydantic.Field(default=None)
    """
    The GECOS (user information) entry for this account.
    """

    gid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The default group ID.
    """

    home_directory: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="homeDirectory"),
        pydantic.Field(alias="homeDirectory", description="The path to the home directory for this account."),
    ] = None
    """
    The path to the home directory for this account.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    operating_system_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPosixAccountOperatingSystemType],
        FieldMetadata(alias="operatingSystemType"),
        pydantic.Field(
            alias="operatingSystemType",
            description="Value indicates whether to use Linux or Windows specific validation logic during PosixAccount mutation.",
        ),
    ] = None
    """
    Value indicates whether to use Linux or Windows specific validation logic during PosixAccount mutation.
    """

    shell: typing.Optional[str] = pydantic.Field(default=None)
    """
    The path to the login shell for this account.
    """

    system_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="systemId"),
        pydantic.Field(
            alias="systemId",
            description="System identifier for which account Username or Uid apply to. If not specified on mutate by a caller it will default to empty value if either Username or Uid are being set. SystemId does require to have a value (even an empty one) because it is included into null-filtered Spanner index used to enforce uniqueness on Username and Uid fields.",
        ),
    ] = None
    """
    System identifier for which account Username or Uid apply to. If not specified on mutate by a caller it will default to empty value if either Username or Uid are being set. SystemId does require to have a value (even an empty one) because it is included into null-filtered Spanner index used to enforce uniqueness on Username and Uid fields.
    """

    uid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user ID.
    """

    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    The username of the account.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
