

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Repository(UniversalBaseModel):
    """
    Repository metadata for the MCP server source code. Enables users and security experts to inspect the code, improving transparency.
    """

    url: str = pydantic.Field()
    """
    Repository URL for browsing source code. Should support both web browsing and git clone operations.
    """

    source: str = pydantic.Field()
    """
    Repository hosting service identifier. Used by registries to determine validation and API access methods.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Repository identifier from the hosting service (e.g., GitHub repo ID). Owned and determined by the source forge. Should remain stable across repository renames and may be used to detect repository resurrection attacks - if a repository is deleted and recreated, the ID should change. For GitHub, use: gh api repos/<owner>/<repo> --jq '.id'
    """

    subfolder: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional relative path from repository root to the server location within a monorepo or nested package structure. Must be a clean relative path.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
