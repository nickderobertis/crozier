

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Branch(UniversalBaseModel):
    """
    A branch is like a separate space, which is based on a specific version of the space or on a specific version of some other branch of the space. Reading & writing features to a branch does not have an effect on the main branch or any other branch of the space.

    A branch can be created by pointing to a base ref. A base ref consists of the base branch (e.g, "main") and the base version of that base branch. New write transactions to the created branch will continue to increase the version counter starting from the base version. Versions in that branch are independent from the versions of the base branch.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The branch ID. It must be unique per space.
    """

    base_ref: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="baseRef"),
        pydantic.Field(
            alias="baseRef",
            description='The reference onto which the branch has been created. A reference describes a target branch and a version within that target branch. References have the following syntax:\n\n`[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>]`\n\nThe "main"-branch is the space itself as it has been created in the first place. Defining the branch as part of the reference only becomes necessary if further branches have been created for the space, which should be addressed by the ref.\n\nSamples:\n  - `main:42` points to version 42 of the "main"-branch\n  - `myBranch:37` Points to version 37 of the branch with ID "myBranch"\n  - `42` points to version 42 of the "main"-branch\n  - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"\n  - `HEAD` points to the latest version of the "main"-branch\n  - `myBranch` points to the latest version of the branch with ID "myBranch"',
        ),
    ] = None
    """
    The reference onto which the branch has been created. A reference describes a target branch and a version within that target branch. References have the following syntax:
    
    `[<branchName (optional, default: main)>:][<version (optional, default: HEAD)>]`
    
    The "main"-branch is the space itself as it has been created in the first place. Defining the branch as part of the reference only becomes necessary if further branches have been created for the space, which should be addressed by the ref.
    
    Samples:
      - `main:42` points to version 42 of the "main"-branch
      - `myBranch:37` Points to version 37 of the branch with ID "myBranch"
      - `42` points to version 42 of the "main"-branch
      - `myBranch:HEAD` points to the latest version of the branch with ID "myBranch"
      - `HEAD` points to the latest version of the "main"-branch
      - `myBranch` points to the latest version of the branch with ID "myBranch"
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
