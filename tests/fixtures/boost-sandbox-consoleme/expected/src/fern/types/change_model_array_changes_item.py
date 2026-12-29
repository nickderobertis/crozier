

import typing

from .assume_role_policy_change_model import AssumeRolePolicyChangeModel
from .generic_file_change_model import GenericFileChangeModel
from .inline_policy_change_model import InlinePolicyChangeModel
from .managed_policy_change_model import ManagedPolicyChangeModel
from .managed_policy_resource_change_model import ManagedPolicyResourceChangeModel
from .permissions_boundary_change_model import PermissionsBoundaryChangeModel
from .resource_policy_change_model import ResourcePolicyChangeModel
from .resource_tag_change_model import ResourceTagChangeModel

ChangeModelArrayChangesItem = typing.Union[
    InlinePolicyChangeModel,
    ManagedPolicyChangeModel,
    PermissionsBoundaryChangeModel,
    ResourcePolicyChangeModel,
    AssumeRolePolicyChangeModel,
    ResourceTagChangeModel,
    GenericFileChangeModel,
    ManagedPolicyResourceChangeModel,
]
