

import typing

from .app_blueprint import AppBlueprint
from .custom_blueprint import CustomBlueprint
from .deployed_blueprint import DeployedBlueprint
from .file_blueprint import FileBlueprint
from .marketplace_blueprint import MarketplaceBlueprint

Blueprint = typing.Union[CustomBlueprint, FileBlueprint, MarketplaceBlueprint, DeployedBlueprint, AppBlueprint]
