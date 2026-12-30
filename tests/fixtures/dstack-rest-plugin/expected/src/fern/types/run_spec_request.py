

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .file_archive_mapping_request import FileArchiveMappingRequest
from .profile_request import ProfileRequest
from .run_spec_request_configuration import RunSpecRequestConfiguration
from .run_spec_request_repo_data import RunSpecRequestRepoData


class RunSpecRequest(UniversalBaseModel):
    run_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The run name. If not set, the run name is generated automatically.
    """

    repo_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Same `repo_id` that is specified when initializing the repo by calling the `/api/project/{project_name}/repos/init` endpoint. If not specified, a default virtual repo is used.
    """

    repo_data: typing.Optional[RunSpecRequestRepoData] = pydantic.Field(default=None)
    """
    The repo data such as the current branch and commit.
    """

    repo_code_hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    The hash of the repo diff. Can be omitted if there is no repo diff.
    """

    repo_dir: typing.Optional[str] = pydantic.Field(default=None)
    """
    The repo path inside the container. Relative paths are resolved relative to the working directory.
    """

    file_archives: typing.Optional[typing.List[FileArchiveMappingRequest]] = pydantic.Field(default=None)
    """
    The list of file archive ID to container path mappings.
    """

    working_dir: typing.Optional[str] = None
    configuration_path: typing.Optional[str] = pydantic.Field(default=None)
    """
    The path to the run configuration YAML file. It can be omitted when using the programmatic API.
    """

    configuration: RunSpecRequestConfiguration
    profile: typing.Optional[ProfileRequest] = pydantic.Field(default=None)
    """
    The profile parameters
    """

    ssh_key_pub: typing.Optional[str] = pydantic.Field(default=None)
    """
    The contents of the SSH public key that will be used to connect to the run. Can be empty only before the run is submitted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
