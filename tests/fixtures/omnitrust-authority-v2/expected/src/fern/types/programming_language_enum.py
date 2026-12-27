

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProgrammingLanguageEnum(enum.StrEnum):
    APACHECONF = "apacheconf"
    BASH = "bash"
    BASIC = "basic"
    C = "c"
    CSHARP = "csharp"
    CPP = "cpp"
    CSS = "css"
    DOCKER = "docker"
    FSHARP = "fsharp"
    GHERKIN = "gherkin"
    GIT = "git"
    GO = "go"
    GRAPHQL = "graphql"
    HTML = "html"
    HTTP = "http"
    INI = "ini"
    JAVA = "java"
    JAVASCRIPT = "javascript"
    JSON = "json"
    KOTLIN = "kotlin"
    LATEX = "latex"
    LISP = "lisp"
    MAKEFILE = "makefile"
    MARKDOWN = "markdown"
    MATLAB = "matlab"
    NGINX = "nginx"
    OBJECTIVEC = "objectivec"
    PERL = "perl"
    PHP = "php"
    POWERSHELL = "powershell"
    PROPERTIES = "properties"
    PYTHON = "python"
    RUBY = "ruby"
    RUST = "rust"
    SMALLTALK = "smalltalk"
    SQL = "sql"
    TYPESCRIPT = "typescript"
    VBNET = "vbnet"
    XQUERY = "xquery"
    XML = "xml"
    YAML = "yaml"

    def visit(
        self,
        apacheconf: typing.Callable[[], T_Result],
        bash: typing.Callable[[], T_Result],
        basic: typing.Callable[[], T_Result],
        c: typing.Callable[[], T_Result],
        csharp: typing.Callable[[], T_Result],
        cpp: typing.Callable[[], T_Result],
        css: typing.Callable[[], T_Result],
        docker: typing.Callable[[], T_Result],
        fsharp: typing.Callable[[], T_Result],
        gherkin: typing.Callable[[], T_Result],
        git: typing.Callable[[], T_Result],
        go: typing.Callable[[], T_Result],
        graphql: typing.Callable[[], T_Result],
        html: typing.Callable[[], T_Result],
        http: typing.Callable[[], T_Result],
        ini: typing.Callable[[], T_Result],
        java: typing.Callable[[], T_Result],
        javascript: typing.Callable[[], T_Result],
        json: typing.Callable[[], T_Result],
        kotlin: typing.Callable[[], T_Result],
        latex: typing.Callable[[], T_Result],
        lisp: typing.Callable[[], T_Result],
        makefile: typing.Callable[[], T_Result],
        markdown: typing.Callable[[], T_Result],
        matlab: typing.Callable[[], T_Result],
        nginx: typing.Callable[[], T_Result],
        objectivec: typing.Callable[[], T_Result],
        perl: typing.Callable[[], T_Result],
        php: typing.Callable[[], T_Result],
        powershell: typing.Callable[[], T_Result],
        properties: typing.Callable[[], T_Result],
        python: typing.Callable[[], T_Result],
        ruby: typing.Callable[[], T_Result],
        rust: typing.Callable[[], T_Result],
        smalltalk: typing.Callable[[], T_Result],
        sql: typing.Callable[[], T_Result],
        typescript: typing.Callable[[], T_Result],
        vbnet: typing.Callable[[], T_Result],
        xquery: typing.Callable[[], T_Result],
        xml: typing.Callable[[], T_Result],
        yaml: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProgrammingLanguageEnum.APACHECONF:
            return apacheconf()
        if self is ProgrammingLanguageEnum.BASH:
            return bash()
        if self is ProgrammingLanguageEnum.BASIC:
            return basic()
        if self is ProgrammingLanguageEnum.C:
            return c()
        if self is ProgrammingLanguageEnum.CSHARP:
            return csharp()
        if self is ProgrammingLanguageEnum.CPP:
            return cpp()
        if self is ProgrammingLanguageEnum.CSS:
            return css()
        if self is ProgrammingLanguageEnum.DOCKER:
            return docker()
        if self is ProgrammingLanguageEnum.FSHARP:
            return fsharp()
        if self is ProgrammingLanguageEnum.GHERKIN:
            return gherkin()
        if self is ProgrammingLanguageEnum.GIT:
            return git()
        if self is ProgrammingLanguageEnum.GO:
            return go()
        if self is ProgrammingLanguageEnum.GRAPHQL:
            return graphql()
        if self is ProgrammingLanguageEnum.HTML:
            return html()
        if self is ProgrammingLanguageEnum.HTTP:
            return http()
        if self is ProgrammingLanguageEnum.INI:
            return ini()
        if self is ProgrammingLanguageEnum.JAVA:
            return java()
        if self is ProgrammingLanguageEnum.JAVASCRIPT:
            return javascript()
        if self is ProgrammingLanguageEnum.JSON:
            return json()
        if self is ProgrammingLanguageEnum.KOTLIN:
            return kotlin()
        if self is ProgrammingLanguageEnum.LATEX:
            return latex()
        if self is ProgrammingLanguageEnum.LISP:
            return lisp()
        if self is ProgrammingLanguageEnum.MAKEFILE:
            return makefile()
        if self is ProgrammingLanguageEnum.MARKDOWN:
            return markdown()
        if self is ProgrammingLanguageEnum.MATLAB:
            return matlab()
        if self is ProgrammingLanguageEnum.NGINX:
            return nginx()
        if self is ProgrammingLanguageEnum.OBJECTIVEC:
            return objectivec()
        if self is ProgrammingLanguageEnum.PERL:
            return perl()
        if self is ProgrammingLanguageEnum.PHP:
            return php()
        if self is ProgrammingLanguageEnum.POWERSHELL:
            return powershell()
        if self is ProgrammingLanguageEnum.PROPERTIES:
            return properties()
        if self is ProgrammingLanguageEnum.PYTHON:
            return python()
        if self is ProgrammingLanguageEnum.RUBY:
            return ruby()
        if self is ProgrammingLanguageEnum.RUST:
            return rust()
        if self is ProgrammingLanguageEnum.SMALLTALK:
            return smalltalk()
        if self is ProgrammingLanguageEnum.SQL:
            return sql()
        if self is ProgrammingLanguageEnum.TYPESCRIPT:
            return typescript()
        if self is ProgrammingLanguageEnum.VBNET:
            return vbnet()
        if self is ProgrammingLanguageEnum.XQUERY:
            return xquery()
        if self is ProgrammingLanguageEnum.XML:
            return xml()
        if self is ProgrammingLanguageEnum.YAML:
            return yaml()
