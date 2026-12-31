

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintInstallationJobSourceBlueprintType(enum.StrEnum):
    CUSTOM = "custom"
    FILE = "file"
    MARKETPLACE = "marketplace"
    DEPLOY = "deploy"
    APP = "app"

    def visit(
        self,
        custom: typing.Callable[[], T_Result],
        file: typing.Callable[[], T_Result],
        marketplace: typing.Callable[[], T_Result],
        deploy: typing.Callable[[], T_Result],
        app: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BlueprintInstallationJobSourceBlueprintType.CUSTOM:
            return custom()
        if self is BlueprintInstallationJobSourceBlueprintType.FILE:
            return file()
        if self is BlueprintInstallationJobSourceBlueprintType.MARKETPLACE:
            return marketplace()
        if self is BlueprintInstallationJobSourceBlueprintType.DEPLOY:
            return deploy()
        if self is BlueprintInstallationJobSourceBlueprintType.APP:
            return app()
