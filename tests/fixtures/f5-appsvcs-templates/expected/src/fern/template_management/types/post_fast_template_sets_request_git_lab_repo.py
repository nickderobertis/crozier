

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class PostFastTemplateSetsRequestGitLabRepo(UniversalBaseModel):
    """
    Install a GitLab repository (or sub-directory in a repository) as a template set
    """

    git_lab_repo: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="gitLabRepo"),
        pydantic.Field(alias="gitLabRepo", description="A GitLab repository to use as a template set"),
    ]
    """
    A GitLab repository to use as a template set
    """

    git_lab_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gitLabUrl"),
        pydantic.Field(alias="gitLabUrl", description="URL to the GitLab instance"),
    ] = None
    """
    URL to the GitLab instance
    """

    git_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gitToken"),
        pydantic.Field(alias="gitToken", description="An API token used to access private repositories"),
    ] = None
    """
    An API token used to access private repositories
    """

    git_sub_dir: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gitSubDir"),
        pydantic.Field(alias="gitSubDir", description="The sub-directory in the git repo to install as a template set"),
    ] = None
    """
    The sub-directory in the git repo to install as a template set
    """

    git_ref: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gitRef"),
        pydantic.Field(alias="gitRef", description="The Git ref to use when fetching the repository"),
    ] = None
    """
    The Git ref to use when fetching the repository
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Template set name to use (defaults gitSubDir if available or the repo name)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
