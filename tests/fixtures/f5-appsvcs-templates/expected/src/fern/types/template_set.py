

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .template_list import TemplateList
from .template_set_data_files_item import TemplateSetDataFilesItem
from .template_set_schemas_item import TemplateSetSchemasItem


class TemplateSet(UniversalBaseModel):
    """
    Template Set.
    """

    name: str = pydantic.Field()
    """
    Name of the Template Set.
    """

    hash: str = pydantic.Field()
    """
    A sha256 hash of the Template hashes.
    """

    supported: bool = pydantic.Field()
    """
    the Template Set is officially supported by F5
    """

    templates: TemplateList
    schemas: typing.List[TemplateSetSchemasItem] = pydantic.Field()
    """
    a list of user-supplied schema
    """

    data_files: typing_extensions.Annotated[
        typing.List[TemplateSetDataFilesItem],
        FieldMetadata(alias="dataFiles"),
        pydantic.Field(alias="dataFiles", description="A list of data files associated with the Template Set."),
    ]
    """
    A list of data files associated with the Template Set.
    """

    git_hub_repo: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gitHubRepo"),
        pydantic.Field(alias="gitHubRepo", description="The GitHub repository used to install the template set"),
    ] = None
    """
    The GitHub repository used to install the template set
    """

    git_lab_repo: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gitLabRepo"),
        pydantic.Field(alias="gitLabRepo", description="The GitLab repository used to install the template set"),
    ] = None
    """
    The GitLab repository used to install the template set
    """

    git_sub_dir: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gitSubDir"),
        pydantic.Field(
            alias="gitSubDir", description="The sub-directory in the git repo from which the template set was installed"
        ),
    ] = None
    """
    The sub-directory in the git repo from which the template set was installed
    """

    git_ref: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gitRef"),
        pydantic.Field(alias="gitRef", description="The Git ref used to fetch the repository"),
    ] = None
    """
    The Git ref used to fetch the repository
    """

    unprotected: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Template Set is installed from publicly availabe GitHub/GitLab repo.
    """

    enabled: bool = pydantic.Field()
    """
    Template Set is installed and ready to use
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
