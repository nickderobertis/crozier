

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMetaClient, RawMetaClient


OMIT = typing.cast(typing.Any, ...)


class MetaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMetaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMetaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMetaClient
        """
        return self._raw_client

    def get_countries_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.meta.get_countries_list()
        """
        _response = self._raw_client.get_countries_list(request_options=request_options)
        return _response.data

    def get_currency_types(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.meta.get_currency_types()
        """
        _response = self._raw_client.get_currency_types(request_options=request_options)
        return _response.data

    def get_mobile_modules(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.meta.get_mobile_modules()
        """
        _response = self._raw_client.get_mobile_modules(request_options=request_options)
        return _response.data

    def get_available_extensions(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Returns a list of installed extensions for the mobile app.
        Each extension includes its code, label, features, and version information.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            List of installed extensions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.meta.get_available_extensions()
        """
        _response = self._raw_client.get_available_extensions(request_options=request_options)
        return _response.data

    def list_manageable_config_models_admin(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Admin-only. Returns the whitelist of configuration / master-data models you can manage via `/meta/config/*` (leave types, holidays, pay grades, job titles, expense categories, etc.). Each item is `{model, label}`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.meta.list_manageable_config_models_admin()
        """
        _response = self._raw_client.list_manageable_config_models_admin(request_options=request_options)
        return _response.data

    def list_config_rows_admin(self, model: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        List all rows of a whitelisted config model (e.g. `LeaveType`, `HoliDay`, `PayGrade`).

        Parameters
        ----------
        model : str
            A whitelisted config/master-data model name (e.g. LeaveType, LeaveRule, HoliDay, PayGrade, JobTitle, EmploymentStatus, ExpensesCategory). List them via GET /meta/config.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.meta.list_config_rows_admin(
            model="model",
        )
        """
        _response = self._raw_client.list_config_rows_admin(model, request_options=request_options)
        return _response.data

    def create_update_a_config_row_admin(
        self,
        model: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create (no `id`) or update (with `id`) a row of a whitelisted config model. The body is the model's own fields — call `GET /meta/config/{model}/describe` to see the exact field names (column list + form field definitions). Runs the model's own validation, save hooks and audit logging.

        Parameters
        ----------
        model : str
            A whitelisted config/master-data model name (e.g. LeaveType, LeaveRule, HoliDay, PayGrade, JobTitle, EmploymentStatus, ExpensesCategory). List them via GET /meta/config.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.meta.create_update_a_config_row_admin(
            model="model",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_update_a_config_row_admin(
            model, request=request, request_options=request_options
        )
        return _response.data

    def describe_a_config_models_fields_admin(
        self, model: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Returns the model's column names and (when defined) its form-field definitions, so you know exactly which fields to send to the create/update endpoint.

        Parameters
        ----------
        model : str
            A whitelisted config/master-data model name (e.g. LeaveType, LeaveRule, HoliDay, PayGrade, JobTitle, EmploymentStatus, ExpensesCategory). List them via GET /meta/config.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.meta.describe_a_config_models_fields_admin(
            model="model",
        )
        """
        _response = self._raw_client.describe_a_config_models_fields_admin(model, request_options=request_options)
        return _response.data

    def delete_a_config_row_admin(
        self, model: str, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a row of a whitelisted config model. The model's own delete guards apply.

        Parameters
        ----------
        model : str
            A whitelisted config/master-data model name (e.g. LeaveType, LeaveRule, HoliDay, PayGrade, JobTitle, EmploymentStatus, ExpensesCategory). List them via GET /meta/config.

        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.meta.delete_a_config_row_admin(
            model="model",
            id=1,
        )
        """
        _response = self._raw_client.delete_a_config_row_admin(model, id, request_options=request_options)
        return _response.data


class AsyncMetaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMetaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMetaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMetaClient
        """
        return self._raw_client

    async def get_countries_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.meta.get_countries_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_countries_list(request_options=request_options)
        return _response.data

    async def get_currency_types(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.meta.get_currency_types()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_currency_types(request_options=request_options)
        return _response.data

    async def get_mobile_modules(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.meta.get_mobile_modules()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mobile_modules(request_options=request_options)
        return _response.data

    async def get_available_extensions(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Returns a list of installed extensions for the mobile app.
        Each extension includes its code, label, features, and version information.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            List of installed extensions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.meta.get_available_extensions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_available_extensions(request_options=request_options)
        return _response.data

    async def list_manageable_config_models_admin(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Admin-only. Returns the whitelist of configuration / master-data models you can manage via `/meta/config/*` (leave types, holidays, pay grades, job titles, expense categories, etc.). Each item is `{model, label}`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.meta.list_manageable_config_models_admin()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_manageable_config_models_admin(request_options=request_options)
        return _response.data

    async def list_config_rows_admin(
        self, model: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        List all rows of a whitelisted config model (e.g. `LeaveType`, `HoliDay`, `PayGrade`).

        Parameters
        ----------
        model : str
            A whitelisted config/master-data model name (e.g. LeaveType, LeaveRule, HoliDay, PayGrade, JobTitle, EmploymentStatus, ExpensesCategory). List them via GET /meta/config.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.meta.list_config_rows_admin(
                model="model",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_config_rows_admin(model, request_options=request_options)
        return _response.data

    async def create_update_a_config_row_admin(
        self,
        model: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create (no `id`) or update (with `id`) a row of a whitelisted config model. The body is the model's own fields — call `GET /meta/config/{model}/describe` to see the exact field names (column list + form field definitions). Runs the model's own validation, save hooks and audit logging.

        Parameters
        ----------
        model : str
            A whitelisted config/master-data model name (e.g. LeaveType, LeaveRule, HoliDay, PayGrade, JobTitle, EmploymentStatus, ExpensesCategory). List them via GET /meta/config.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.meta.create_update_a_config_row_admin(
                model="model",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_update_a_config_row_admin(
            model, request=request, request_options=request_options
        )
        return _response.data

    async def describe_a_config_models_fields_admin(
        self, model: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Returns the model's column names and (when defined) its form-field definitions, so you know exactly which fields to send to the create/update endpoint.

        Parameters
        ----------
        model : str
            A whitelisted config/master-data model name (e.g. LeaveType, LeaveRule, HoliDay, PayGrade, JobTitle, EmploymentStatus, ExpensesCategory). List them via GET /meta/config.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.meta.describe_a_config_models_fields_admin(
                model="model",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.describe_a_config_models_fields_admin(model, request_options=request_options)
        return _response.data

    async def delete_a_config_row_admin(
        self, model: str, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a row of a whitelisted config model. The model's own delete guards apply.

        Parameters
        ----------
        model : str
            A whitelisted config/master-data model name (e.g. LeaveType, LeaveRule, HoliDay, PayGrade, JobTitle, EmploymentStatus, ExpensesCategory). List them via GET /meta/config.

        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.meta.delete_a_config_row_admin(
                model="model",
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_config_row_admin(model, id, request_options=request_options)
        return _response.data
