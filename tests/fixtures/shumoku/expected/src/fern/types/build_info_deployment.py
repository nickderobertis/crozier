

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BuildInfoDeployment(enum.StrEnum):
    DOCKER = "docker"
    DOCKER_COMPOSE = "docker-compose"
    KUBERNETES = "kubernetes"
    SOURCE = "source"

    def visit(
        self,
        docker: typing.Callable[[], T_Result],
        docker_compose: typing.Callable[[], T_Result],
        kubernetes: typing.Callable[[], T_Result],
        source: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BuildInfoDeployment.DOCKER:
            return docker()
        if self is BuildInfoDeployment.DOCKER_COMPOSE:
            return docker_compose()
        if self is BuildInfoDeployment.KUBERNETES:
            return kubernetes()
        if self is BuildInfoDeployment.SOURCE:
            return source()
