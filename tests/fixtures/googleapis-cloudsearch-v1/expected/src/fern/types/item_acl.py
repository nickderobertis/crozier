

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .item_acl_acl_inheritance_type import ItemAclAclInheritanceType
from .principal import Principal


class ItemAcl(UniversalBaseModel):
    """
    Access control list information for the item. For more information see [Map ACLs](https://developers.google.com/cloud-search/docs/guides/acls).
    """

    acl_inheritance_type: typing_extensions.Annotated[
        typing.Optional[ItemAclAclInheritanceType],
        FieldMetadata(alias="aclInheritanceType"),
        pydantic.Field(
            alias="aclInheritanceType",
            description="Sets the type of access rules to apply when an item inherits its ACL from a parent. This should always be set in tandem with the inheritAclFrom field. Also, when the inheritAclFrom field is set, this field should be set to a valid AclInheritanceType.",
        ),
    ] = None
    """
    Sets the type of access rules to apply when an item inherits its ACL from a parent. This should always be set in tandem with the inheritAclFrom field. Also, when the inheritAclFrom field is set, this field should be set to a valid AclInheritanceType.
    """

    denied_readers: typing_extensions.Annotated[
        typing.Optional[typing.List[Principal]],
        FieldMetadata(alias="deniedReaders"),
        pydantic.Field(
            alias="deniedReaders",
            description="List of principals who are explicitly denied access to the item in search results. While principals are denied access by default, use denied readers to handle exceptions and override the list allowed readers. The maximum number of elements is 100.",
        ),
    ] = None
    """
    List of principals who are explicitly denied access to the item in search results. While principals are denied access by default, use denied readers to handle exceptions and override the list allowed readers. The maximum number of elements is 100.
    """

    inherit_acl_from: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inheritAclFrom"),
        pydantic.Field(
            alias="inheritAclFrom",
            description="The name of the item to inherit the Access Permission List (ACL) from. Note: ACL inheritance *only* provides access permissions to child items and does not define structural relationships, nor does it provide convenient ways to delete large groups of items. Deleting an ACL parent from the index only alters the access permissions of child items that reference the parent in the inheritAclFrom field. The item is still in the index, but may not visible in search results. By contrast, deletion of a container item also deletes all items that reference the container via the containerName field. The maximum length for this field is 1536 characters.",
        ),
    ] = None
    """
    The name of the item to inherit the Access Permission List (ACL) from. Note: ACL inheritance *only* provides access permissions to child items and does not define structural relationships, nor does it provide convenient ways to delete large groups of items. Deleting an ACL parent from the index only alters the access permissions of child items that reference the parent in the inheritAclFrom field. The item is still in the index, but may not visible in search results. By contrast, deletion of a container item also deletes all items that reference the container via the containerName field. The maximum length for this field is 1536 characters.
    """

    owners: typing.Optional[typing.List[Principal]] = pydantic.Field(default=None)
    """
    Optional. List of owners for the item. This field has no bearing on document access permissions. It does, however, offer a slight ranking boosts items where the querying user is an owner. The maximum number of elements is 5.
    """

    readers: typing.Optional[typing.List[Principal]] = pydantic.Field(default=None)
    """
    List of principals who are allowed to see the item in search results. Optional if inheriting permissions from another item or if the item is not intended to be visible, such as virtual containers. The maximum number of elements is 1000.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
