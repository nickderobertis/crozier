

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.form import Form
from ..types.form_border_radius import FormBorderRadius
from ..types.form_captcha_provider import FormCaptchaProvider
from ..types.form_dark_mode import FormDarkMode
from ..types.form_list_item import FormListItem
from ..types.form_property import FormProperty
from ..types.form_size import FormSize
from ..types.form_submission_retention_unit import FormSubmissionRetentionUnit
from ..types.form_theme import FormTheme
from ..types.form_visibility import FormVisibility
from ..types.form_width import FormWidth
from .raw_client import AsyncRawFormsClient, RawFormsClient
from .types.get_open_workspaces_workspace_id_forms_response import GetOpenWorkspacesWorkspaceIdFormsResponse


OMIT = typing.cast(typing.Any, ...)


class FormsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFormsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFormsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFormsClient
        """
        return self._raw_client

    def list_workspace_forms(
        self,
        workspace_id: float,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetOpenWorkspacesWorkspaceIdFormsResponse:
        """
        Retrieve all forms within a specific workspace. Returns lightweight form summaries (excludes `properties`). Use the Get Form endpoint to retrieve the full form with all fields. Requires `forms-read` ability.

        Parameters
        ----------
        workspace_id : float
            ID of the workspace to retrieve forms from.

        page : typing.Optional[float]
            Pagination page number

        per_page : typing.Optional[float]
            Number of forms per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOpenWorkspacesWorkspaceIdFormsResponse
            Successful

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.forms.list_workspace_forms(
            workspace_id=1.1,
        )
        """
        _response = self._raw_client.list_workspace_forms(
            workspace_id, page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    def list_forms(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[FormListItem]:
        """
        Retrieve all forms accessible to the token holder across all workspaces. Returns lightweight form summaries (excludes `properties`). **Deprecated**: Use `/open/workspaces/{workspaceId}/forms` instead.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FormListItem]
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.forms.list_forms()
        """
        _response = self._raw_client.list_forms(request_options=request_options)
        return _response.data

    def create_form(
        self,
        *,
        id: typing.Optional[float] = OMIT,
        slug: typing.Optional[str] = OMIT,
        workspace_id: typing.Optional[float] = OMIT,
        title: typing.Optional[str] = OMIT,
        visibility: typing.Optional[FormVisibility] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        language: typing.Optional[str] = OMIT,
        custom_domain: typing.Optional[str] = OMIT,
        theme: typing.Optional[FormTheme] = OMIT,
        font_family: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        dark_mode: typing.Optional[FormDarkMode] = OMIT,
        width: typing.Optional[FormWidth] = OMIT,
        size: typing.Optional[FormSize] = OMIT,
        border_radius: typing.Optional[FormBorderRadius] = OMIT,
        layout_rtl: typing.Optional[bool] = OMIT,
        uppercase_labels: typing.Optional[bool] = OMIT,
        cover_picture: typing.Optional[str] = OMIT,
        logo_picture: typing.Optional[str] = OMIT,
        no_branding: typing.Optional[bool] = OMIT,
        transparent_background: typing.Optional[bool] = OMIT,
        submit_button_text: typing.Optional[str] = OMIT,
        submitted_text: typing.Optional[str] = OMIT,
        redirect_url: typing.Optional[str] = OMIT,
        re_fillable: typing.Optional[bool] = OMIT,
        re_fill_button_text: typing.Optional[str] = OMIT,
        confetti_on_submission: typing.Optional[bool] = OMIT,
        show_progress_bar: typing.Optional[bool] = OMIT,
        submission_retention_value: typing.Optional[int] = OMIT,
        submission_retention_unit: typing.Optional[FormSubmissionRetentionUnit] = OMIT,
        closes_at: typing.Optional[dt.datetime] = OMIT,
        closed_text: typing.Optional[str] = OMIT,
        max_submissions_count: typing.Optional[int] = OMIT,
        max_submissions_reached_text: typing.Optional[str] = OMIT,
        auto_save: typing.Optional[bool] = OMIT,
        auto_focus: typing.Optional[bool] = OMIT,
        enable_partial_submissions: typing.Optional[bool] = OMIT,
        editable_submissions: typing.Optional[bool] = OMIT,
        editable_submissions_button_text: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        use_captcha: typing.Optional[bool] = OMIT,
        captcha_provider: typing.Optional[FormCaptchaProvider] = OMIT,
        can_be_indexed: typing.Optional[bool] = OMIT,
        seo_meta: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        custom_code: typing.Optional[str] = OMIT,
        database_fields_update: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        properties: typing.Optional[typing.Sequence[FormProperty]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Form:
        """
        Create a new form; requires forms-write ability.

        Parameters
        ----------
        id : typing.Optional[float]
            The unique identifier for the form.

        slug : typing.Optional[str]
            The URL-friendly slug for the form.

        workspace_id : typing.Optional[float]
            ID of the workspace that owns the form.

        title : typing.Optional[str]
            The title of the form.

        visibility : typing.Optional[FormVisibility]
            The current visibility state of the form.

        tags : typing.Optional[typing.Sequence[str]]

        language : typing.Optional[str]
            Two-letter ISO language code.

        custom_domain : typing.Optional[str]

        theme : typing.Optional[FormTheme]

        font_family : typing.Optional[str]

        color : typing.Optional[str]

        dark_mode : typing.Optional[FormDarkMode]

        width : typing.Optional[FormWidth]

        size : typing.Optional[FormSize]

        border_radius : typing.Optional[FormBorderRadius]

        layout_rtl : typing.Optional[bool]

        uppercase_labels : typing.Optional[bool]

        cover_picture : typing.Optional[str]

        logo_picture : typing.Optional[str]

        no_branding : typing.Optional[bool]
            Whether to hide the OpnForm branding.

        transparent_background : typing.Optional[bool]
            Transparent background when form is embedded.

        submit_button_text : typing.Optional[str]

        submitted_text : typing.Optional[str]

        redirect_url : typing.Optional[str]

        re_fillable : typing.Optional[bool]

        re_fill_button_text : typing.Optional[str]

        confetti_on_submission : typing.Optional[bool]

        show_progress_bar : typing.Optional[bool]

        submission_retention_value : typing.Optional[int]
            Number of retention units before a submission is permanently deleted. Set this and submission_retention_unit to null to disable automatic deletion.

        submission_retention_unit : typing.Optional[FormSubmissionRetentionUnit]
            Calendar unit used by submission_retention_value. Both retention fields must be provided together.

        closes_at : typing.Optional[dt.datetime]

        closed_text : typing.Optional[str]

        max_submissions_count : typing.Optional[int]

        max_submissions_reached_text : typing.Optional[str]

        auto_save : typing.Optional[bool]

        auto_focus : typing.Optional[bool]

        enable_partial_submissions : typing.Optional[bool]

        editable_submissions : typing.Optional[bool]

        editable_submissions_button_text : typing.Optional[str]

        password : typing.Optional[str]

        use_captcha : typing.Optional[bool]

        captcha_provider : typing.Optional[FormCaptchaProvider]

        can_be_indexed : typing.Optional[bool]

        seo_meta : typing.Optional[typing.Dict[str, typing.Any]]

        custom_code : typing.Optional[str]

        database_fields_update : typing.Optional[typing.Sequence[typing.Any]]

        properties : typing.Optional[typing.Sequence[FormProperty]]
            An array of field and layout blocks that make up the form.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Form
            Form created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.forms.create_form()
        """
        _response = self._raw_client.create_form(
            id=id,
            slug=slug,
            workspace_id=workspace_id,
            title=title,
            visibility=visibility,
            tags=tags,
            language=language,
            custom_domain=custom_domain,
            theme=theme,
            font_family=font_family,
            color=color,
            dark_mode=dark_mode,
            width=width,
            size=size,
            border_radius=border_radius,
            layout_rtl=layout_rtl,
            uppercase_labels=uppercase_labels,
            cover_picture=cover_picture,
            logo_picture=logo_picture,
            no_branding=no_branding,
            transparent_background=transparent_background,
            submit_button_text=submit_button_text,
            submitted_text=submitted_text,
            redirect_url=redirect_url,
            re_fillable=re_fillable,
            re_fill_button_text=re_fill_button_text,
            confetti_on_submission=confetti_on_submission,
            show_progress_bar=show_progress_bar,
            submission_retention_value=submission_retention_value,
            submission_retention_unit=submission_retention_unit,
            closes_at=closes_at,
            closed_text=closed_text,
            max_submissions_count=max_submissions_count,
            max_submissions_reached_text=max_submissions_reached_text,
            auto_save=auto_save,
            auto_focus=auto_focus,
            enable_partial_submissions=enable_partial_submissions,
            editable_submissions=editable_submissions,
            editable_submissions_button_text=editable_submissions_button_text,
            password=password,
            use_captcha=use_captcha,
            captcha_provider=captcha_provider,
            can_be_indexed=can_be_indexed,
            seo_meta=seo_meta,
            custom_code=custom_code,
            database_fields_update=database_fields_update,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    def get_form(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> Form:
        """
        Retrieve a single form.

        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Form
            Successful

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.forms.get_form(
            slug="slug",
        )
        """
        _response = self._raw_client.get_form(slug, request_options=request_options)
        return _response.data

    def update_form(
        self,
        id_: float,
        *,
        id: typing.Optional[float] = OMIT,
        slug: typing.Optional[str] = OMIT,
        workspace_id: typing.Optional[float] = OMIT,
        title: typing.Optional[str] = OMIT,
        visibility: typing.Optional[FormVisibility] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        language: typing.Optional[str] = OMIT,
        custom_domain: typing.Optional[str] = OMIT,
        theme: typing.Optional[FormTheme] = OMIT,
        font_family: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        dark_mode: typing.Optional[FormDarkMode] = OMIT,
        width: typing.Optional[FormWidth] = OMIT,
        size: typing.Optional[FormSize] = OMIT,
        border_radius: typing.Optional[FormBorderRadius] = OMIT,
        layout_rtl: typing.Optional[bool] = OMIT,
        uppercase_labels: typing.Optional[bool] = OMIT,
        cover_picture: typing.Optional[str] = OMIT,
        logo_picture: typing.Optional[str] = OMIT,
        no_branding: typing.Optional[bool] = OMIT,
        transparent_background: typing.Optional[bool] = OMIT,
        submit_button_text: typing.Optional[str] = OMIT,
        submitted_text: typing.Optional[str] = OMIT,
        redirect_url: typing.Optional[str] = OMIT,
        re_fillable: typing.Optional[bool] = OMIT,
        re_fill_button_text: typing.Optional[str] = OMIT,
        confetti_on_submission: typing.Optional[bool] = OMIT,
        show_progress_bar: typing.Optional[bool] = OMIT,
        submission_retention_value: typing.Optional[int] = OMIT,
        submission_retention_unit: typing.Optional[FormSubmissionRetentionUnit] = OMIT,
        closes_at: typing.Optional[dt.datetime] = OMIT,
        closed_text: typing.Optional[str] = OMIT,
        max_submissions_count: typing.Optional[int] = OMIT,
        max_submissions_reached_text: typing.Optional[str] = OMIT,
        auto_save: typing.Optional[bool] = OMIT,
        auto_focus: typing.Optional[bool] = OMIT,
        enable_partial_submissions: typing.Optional[bool] = OMIT,
        editable_submissions: typing.Optional[bool] = OMIT,
        editable_submissions_button_text: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        use_captcha: typing.Optional[bool] = OMIT,
        captcha_provider: typing.Optional[FormCaptchaProvider] = OMIT,
        can_be_indexed: typing.Optional[bool] = OMIT,
        seo_meta: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        custom_code: typing.Optional[str] = OMIT,
        database_fields_update: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        properties: typing.Optional[typing.Sequence[FormProperty]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Form:
        """
        Update an existing form. Requires `forms-write`.

        Parameters
        ----------
        id_ : float

        id : typing.Optional[float]
            The unique identifier for the form.

        slug : typing.Optional[str]
            The URL-friendly slug for the form.

        workspace_id : typing.Optional[float]
            ID of the workspace that owns the form.

        title : typing.Optional[str]
            The title of the form.

        visibility : typing.Optional[FormVisibility]
            The current visibility state of the form.

        tags : typing.Optional[typing.Sequence[str]]

        language : typing.Optional[str]
            Two-letter ISO language code.

        custom_domain : typing.Optional[str]

        theme : typing.Optional[FormTheme]

        font_family : typing.Optional[str]

        color : typing.Optional[str]

        dark_mode : typing.Optional[FormDarkMode]

        width : typing.Optional[FormWidth]

        size : typing.Optional[FormSize]

        border_radius : typing.Optional[FormBorderRadius]

        layout_rtl : typing.Optional[bool]

        uppercase_labels : typing.Optional[bool]

        cover_picture : typing.Optional[str]

        logo_picture : typing.Optional[str]

        no_branding : typing.Optional[bool]
            Whether to hide the OpnForm branding.

        transparent_background : typing.Optional[bool]
            Transparent background when form is embedded.

        submit_button_text : typing.Optional[str]

        submitted_text : typing.Optional[str]

        redirect_url : typing.Optional[str]

        re_fillable : typing.Optional[bool]

        re_fill_button_text : typing.Optional[str]

        confetti_on_submission : typing.Optional[bool]

        show_progress_bar : typing.Optional[bool]

        submission_retention_value : typing.Optional[int]
            Number of retention units before a submission is permanently deleted. Set this and submission_retention_unit to null to disable automatic deletion.

        submission_retention_unit : typing.Optional[FormSubmissionRetentionUnit]
            Calendar unit used by submission_retention_value. Both retention fields must be provided together.

        closes_at : typing.Optional[dt.datetime]

        closed_text : typing.Optional[str]

        max_submissions_count : typing.Optional[int]

        max_submissions_reached_text : typing.Optional[str]

        auto_save : typing.Optional[bool]

        auto_focus : typing.Optional[bool]

        enable_partial_submissions : typing.Optional[bool]

        editable_submissions : typing.Optional[bool]

        editable_submissions_button_text : typing.Optional[str]

        password : typing.Optional[str]

        use_captcha : typing.Optional[bool]

        captcha_provider : typing.Optional[FormCaptchaProvider]

        can_be_indexed : typing.Optional[bool]

        seo_meta : typing.Optional[typing.Dict[str, typing.Any]]

        custom_code : typing.Optional[str]

        database_fields_update : typing.Optional[typing.Sequence[typing.Any]]

        properties : typing.Optional[typing.Sequence[FormProperty]]
            An array of field and layout blocks that make up the form.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Form
            Updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.forms.update_form(
            id_=1.1,
        )
        """
        _response = self._raw_client.update_form(
            id_,
            id=id,
            slug=slug,
            workspace_id=workspace_id,
            title=title,
            visibility=visibility,
            tags=tags,
            language=language,
            custom_domain=custom_domain,
            theme=theme,
            font_family=font_family,
            color=color,
            dark_mode=dark_mode,
            width=width,
            size=size,
            border_radius=border_radius,
            layout_rtl=layout_rtl,
            uppercase_labels=uppercase_labels,
            cover_picture=cover_picture,
            logo_picture=logo_picture,
            no_branding=no_branding,
            transparent_background=transparent_background,
            submit_button_text=submit_button_text,
            submitted_text=submitted_text,
            redirect_url=redirect_url,
            re_fillable=re_fillable,
            re_fill_button_text=re_fill_button_text,
            confetti_on_submission=confetti_on_submission,
            show_progress_bar=show_progress_bar,
            submission_retention_value=submission_retention_value,
            submission_retention_unit=submission_retention_unit,
            closes_at=closes_at,
            closed_text=closed_text,
            max_submissions_count=max_submissions_count,
            max_submissions_reached_text=max_submissions_reached_text,
            auto_save=auto_save,
            auto_focus=auto_focus,
            enable_partial_submissions=enable_partial_submissions,
            editable_submissions=editable_submissions,
            editable_submissions_button_text=editable_submissions_button_text,
            password=password,
            use_captcha=use_captcha,
            captcha_provider=captcha_provider,
            can_be_indexed=can_be_indexed,
            seo_meta=seo_meta,
            custom_code=custom_code,
            database_fields_update=database_fields_update,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    def delete_form(self, id: float, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a form. Requires `forms-write`.

        Parameters
        ----------
        id : float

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
        client.forms.delete_form(
            id=1.1,
        )
        """
        _response = self._raw_client.delete_form(id, request_options=request_options)
        return _response.data


class AsyncFormsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFormsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFormsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFormsClient
        """
        return self._raw_client

    async def list_workspace_forms(
        self,
        workspace_id: float,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetOpenWorkspacesWorkspaceIdFormsResponse:
        """
        Retrieve all forms within a specific workspace. Returns lightweight form summaries (excludes `properties`). Use the Get Form endpoint to retrieve the full form with all fields. Requires `forms-read` ability.

        Parameters
        ----------
        workspace_id : float
            ID of the workspace to retrieve forms from.

        page : typing.Optional[float]
            Pagination page number

        per_page : typing.Optional[float]
            Number of forms per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOpenWorkspacesWorkspaceIdFormsResponse
            Successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.forms.list_workspace_forms(
                workspace_id=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_workspace_forms(
            workspace_id, page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    async def list_forms(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[FormListItem]:
        """
        Retrieve all forms accessible to the token holder across all workspaces. Returns lightweight form summaries (excludes `properties`). **Deprecated**: Use `/open/workspaces/{workspaceId}/forms` instead.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FormListItem]
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.forms.list_forms()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_forms(request_options=request_options)
        return _response.data

    async def create_form(
        self,
        *,
        id: typing.Optional[float] = OMIT,
        slug: typing.Optional[str] = OMIT,
        workspace_id: typing.Optional[float] = OMIT,
        title: typing.Optional[str] = OMIT,
        visibility: typing.Optional[FormVisibility] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        language: typing.Optional[str] = OMIT,
        custom_domain: typing.Optional[str] = OMIT,
        theme: typing.Optional[FormTheme] = OMIT,
        font_family: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        dark_mode: typing.Optional[FormDarkMode] = OMIT,
        width: typing.Optional[FormWidth] = OMIT,
        size: typing.Optional[FormSize] = OMIT,
        border_radius: typing.Optional[FormBorderRadius] = OMIT,
        layout_rtl: typing.Optional[bool] = OMIT,
        uppercase_labels: typing.Optional[bool] = OMIT,
        cover_picture: typing.Optional[str] = OMIT,
        logo_picture: typing.Optional[str] = OMIT,
        no_branding: typing.Optional[bool] = OMIT,
        transparent_background: typing.Optional[bool] = OMIT,
        submit_button_text: typing.Optional[str] = OMIT,
        submitted_text: typing.Optional[str] = OMIT,
        redirect_url: typing.Optional[str] = OMIT,
        re_fillable: typing.Optional[bool] = OMIT,
        re_fill_button_text: typing.Optional[str] = OMIT,
        confetti_on_submission: typing.Optional[bool] = OMIT,
        show_progress_bar: typing.Optional[bool] = OMIT,
        submission_retention_value: typing.Optional[int] = OMIT,
        submission_retention_unit: typing.Optional[FormSubmissionRetentionUnit] = OMIT,
        closes_at: typing.Optional[dt.datetime] = OMIT,
        closed_text: typing.Optional[str] = OMIT,
        max_submissions_count: typing.Optional[int] = OMIT,
        max_submissions_reached_text: typing.Optional[str] = OMIT,
        auto_save: typing.Optional[bool] = OMIT,
        auto_focus: typing.Optional[bool] = OMIT,
        enable_partial_submissions: typing.Optional[bool] = OMIT,
        editable_submissions: typing.Optional[bool] = OMIT,
        editable_submissions_button_text: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        use_captcha: typing.Optional[bool] = OMIT,
        captcha_provider: typing.Optional[FormCaptchaProvider] = OMIT,
        can_be_indexed: typing.Optional[bool] = OMIT,
        seo_meta: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        custom_code: typing.Optional[str] = OMIT,
        database_fields_update: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        properties: typing.Optional[typing.Sequence[FormProperty]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Form:
        """
        Create a new form; requires forms-write ability.

        Parameters
        ----------
        id : typing.Optional[float]
            The unique identifier for the form.

        slug : typing.Optional[str]
            The URL-friendly slug for the form.

        workspace_id : typing.Optional[float]
            ID of the workspace that owns the form.

        title : typing.Optional[str]
            The title of the form.

        visibility : typing.Optional[FormVisibility]
            The current visibility state of the form.

        tags : typing.Optional[typing.Sequence[str]]

        language : typing.Optional[str]
            Two-letter ISO language code.

        custom_domain : typing.Optional[str]

        theme : typing.Optional[FormTheme]

        font_family : typing.Optional[str]

        color : typing.Optional[str]

        dark_mode : typing.Optional[FormDarkMode]

        width : typing.Optional[FormWidth]

        size : typing.Optional[FormSize]

        border_radius : typing.Optional[FormBorderRadius]

        layout_rtl : typing.Optional[bool]

        uppercase_labels : typing.Optional[bool]

        cover_picture : typing.Optional[str]

        logo_picture : typing.Optional[str]

        no_branding : typing.Optional[bool]
            Whether to hide the OpnForm branding.

        transparent_background : typing.Optional[bool]
            Transparent background when form is embedded.

        submit_button_text : typing.Optional[str]

        submitted_text : typing.Optional[str]

        redirect_url : typing.Optional[str]

        re_fillable : typing.Optional[bool]

        re_fill_button_text : typing.Optional[str]

        confetti_on_submission : typing.Optional[bool]

        show_progress_bar : typing.Optional[bool]

        submission_retention_value : typing.Optional[int]
            Number of retention units before a submission is permanently deleted. Set this and submission_retention_unit to null to disable automatic deletion.

        submission_retention_unit : typing.Optional[FormSubmissionRetentionUnit]
            Calendar unit used by submission_retention_value. Both retention fields must be provided together.

        closes_at : typing.Optional[dt.datetime]

        closed_text : typing.Optional[str]

        max_submissions_count : typing.Optional[int]

        max_submissions_reached_text : typing.Optional[str]

        auto_save : typing.Optional[bool]

        auto_focus : typing.Optional[bool]

        enable_partial_submissions : typing.Optional[bool]

        editable_submissions : typing.Optional[bool]

        editable_submissions_button_text : typing.Optional[str]

        password : typing.Optional[str]

        use_captcha : typing.Optional[bool]

        captcha_provider : typing.Optional[FormCaptchaProvider]

        can_be_indexed : typing.Optional[bool]

        seo_meta : typing.Optional[typing.Dict[str, typing.Any]]

        custom_code : typing.Optional[str]

        database_fields_update : typing.Optional[typing.Sequence[typing.Any]]

        properties : typing.Optional[typing.Sequence[FormProperty]]
            An array of field and layout blocks that make up the form.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Form
            Form created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.forms.create_form()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_form(
            id=id,
            slug=slug,
            workspace_id=workspace_id,
            title=title,
            visibility=visibility,
            tags=tags,
            language=language,
            custom_domain=custom_domain,
            theme=theme,
            font_family=font_family,
            color=color,
            dark_mode=dark_mode,
            width=width,
            size=size,
            border_radius=border_radius,
            layout_rtl=layout_rtl,
            uppercase_labels=uppercase_labels,
            cover_picture=cover_picture,
            logo_picture=logo_picture,
            no_branding=no_branding,
            transparent_background=transparent_background,
            submit_button_text=submit_button_text,
            submitted_text=submitted_text,
            redirect_url=redirect_url,
            re_fillable=re_fillable,
            re_fill_button_text=re_fill_button_text,
            confetti_on_submission=confetti_on_submission,
            show_progress_bar=show_progress_bar,
            submission_retention_value=submission_retention_value,
            submission_retention_unit=submission_retention_unit,
            closes_at=closes_at,
            closed_text=closed_text,
            max_submissions_count=max_submissions_count,
            max_submissions_reached_text=max_submissions_reached_text,
            auto_save=auto_save,
            auto_focus=auto_focus,
            enable_partial_submissions=enable_partial_submissions,
            editable_submissions=editable_submissions,
            editable_submissions_button_text=editable_submissions_button_text,
            password=password,
            use_captcha=use_captcha,
            captcha_provider=captcha_provider,
            can_be_indexed=can_be_indexed,
            seo_meta=seo_meta,
            custom_code=custom_code,
            database_fields_update=database_fields_update,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    async def get_form(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> Form:
        """
        Retrieve a single form.

        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Form
            Successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.forms.get_form(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_form(slug, request_options=request_options)
        return _response.data

    async def update_form(
        self,
        id_: float,
        *,
        id: typing.Optional[float] = OMIT,
        slug: typing.Optional[str] = OMIT,
        workspace_id: typing.Optional[float] = OMIT,
        title: typing.Optional[str] = OMIT,
        visibility: typing.Optional[FormVisibility] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        language: typing.Optional[str] = OMIT,
        custom_domain: typing.Optional[str] = OMIT,
        theme: typing.Optional[FormTheme] = OMIT,
        font_family: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        dark_mode: typing.Optional[FormDarkMode] = OMIT,
        width: typing.Optional[FormWidth] = OMIT,
        size: typing.Optional[FormSize] = OMIT,
        border_radius: typing.Optional[FormBorderRadius] = OMIT,
        layout_rtl: typing.Optional[bool] = OMIT,
        uppercase_labels: typing.Optional[bool] = OMIT,
        cover_picture: typing.Optional[str] = OMIT,
        logo_picture: typing.Optional[str] = OMIT,
        no_branding: typing.Optional[bool] = OMIT,
        transparent_background: typing.Optional[bool] = OMIT,
        submit_button_text: typing.Optional[str] = OMIT,
        submitted_text: typing.Optional[str] = OMIT,
        redirect_url: typing.Optional[str] = OMIT,
        re_fillable: typing.Optional[bool] = OMIT,
        re_fill_button_text: typing.Optional[str] = OMIT,
        confetti_on_submission: typing.Optional[bool] = OMIT,
        show_progress_bar: typing.Optional[bool] = OMIT,
        submission_retention_value: typing.Optional[int] = OMIT,
        submission_retention_unit: typing.Optional[FormSubmissionRetentionUnit] = OMIT,
        closes_at: typing.Optional[dt.datetime] = OMIT,
        closed_text: typing.Optional[str] = OMIT,
        max_submissions_count: typing.Optional[int] = OMIT,
        max_submissions_reached_text: typing.Optional[str] = OMIT,
        auto_save: typing.Optional[bool] = OMIT,
        auto_focus: typing.Optional[bool] = OMIT,
        enable_partial_submissions: typing.Optional[bool] = OMIT,
        editable_submissions: typing.Optional[bool] = OMIT,
        editable_submissions_button_text: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        use_captcha: typing.Optional[bool] = OMIT,
        captcha_provider: typing.Optional[FormCaptchaProvider] = OMIT,
        can_be_indexed: typing.Optional[bool] = OMIT,
        seo_meta: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        custom_code: typing.Optional[str] = OMIT,
        database_fields_update: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        properties: typing.Optional[typing.Sequence[FormProperty]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Form:
        """
        Update an existing form. Requires `forms-write`.

        Parameters
        ----------
        id_ : float

        id : typing.Optional[float]
            The unique identifier for the form.

        slug : typing.Optional[str]
            The URL-friendly slug for the form.

        workspace_id : typing.Optional[float]
            ID of the workspace that owns the form.

        title : typing.Optional[str]
            The title of the form.

        visibility : typing.Optional[FormVisibility]
            The current visibility state of the form.

        tags : typing.Optional[typing.Sequence[str]]

        language : typing.Optional[str]
            Two-letter ISO language code.

        custom_domain : typing.Optional[str]

        theme : typing.Optional[FormTheme]

        font_family : typing.Optional[str]

        color : typing.Optional[str]

        dark_mode : typing.Optional[FormDarkMode]

        width : typing.Optional[FormWidth]

        size : typing.Optional[FormSize]

        border_radius : typing.Optional[FormBorderRadius]

        layout_rtl : typing.Optional[bool]

        uppercase_labels : typing.Optional[bool]

        cover_picture : typing.Optional[str]

        logo_picture : typing.Optional[str]

        no_branding : typing.Optional[bool]
            Whether to hide the OpnForm branding.

        transparent_background : typing.Optional[bool]
            Transparent background when form is embedded.

        submit_button_text : typing.Optional[str]

        submitted_text : typing.Optional[str]

        redirect_url : typing.Optional[str]

        re_fillable : typing.Optional[bool]

        re_fill_button_text : typing.Optional[str]

        confetti_on_submission : typing.Optional[bool]

        show_progress_bar : typing.Optional[bool]

        submission_retention_value : typing.Optional[int]
            Number of retention units before a submission is permanently deleted. Set this and submission_retention_unit to null to disable automatic deletion.

        submission_retention_unit : typing.Optional[FormSubmissionRetentionUnit]
            Calendar unit used by submission_retention_value. Both retention fields must be provided together.

        closes_at : typing.Optional[dt.datetime]

        closed_text : typing.Optional[str]

        max_submissions_count : typing.Optional[int]

        max_submissions_reached_text : typing.Optional[str]

        auto_save : typing.Optional[bool]

        auto_focus : typing.Optional[bool]

        enable_partial_submissions : typing.Optional[bool]

        editable_submissions : typing.Optional[bool]

        editable_submissions_button_text : typing.Optional[str]

        password : typing.Optional[str]

        use_captcha : typing.Optional[bool]

        captcha_provider : typing.Optional[FormCaptchaProvider]

        can_be_indexed : typing.Optional[bool]

        seo_meta : typing.Optional[typing.Dict[str, typing.Any]]

        custom_code : typing.Optional[str]

        database_fields_update : typing.Optional[typing.Sequence[typing.Any]]

        properties : typing.Optional[typing.Sequence[FormProperty]]
            An array of field and layout blocks that make up the form.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Form
            Updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.forms.update_form(
                id_=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_form(
            id_,
            id=id,
            slug=slug,
            workspace_id=workspace_id,
            title=title,
            visibility=visibility,
            tags=tags,
            language=language,
            custom_domain=custom_domain,
            theme=theme,
            font_family=font_family,
            color=color,
            dark_mode=dark_mode,
            width=width,
            size=size,
            border_radius=border_radius,
            layout_rtl=layout_rtl,
            uppercase_labels=uppercase_labels,
            cover_picture=cover_picture,
            logo_picture=logo_picture,
            no_branding=no_branding,
            transparent_background=transparent_background,
            submit_button_text=submit_button_text,
            submitted_text=submitted_text,
            redirect_url=redirect_url,
            re_fillable=re_fillable,
            re_fill_button_text=re_fill_button_text,
            confetti_on_submission=confetti_on_submission,
            show_progress_bar=show_progress_bar,
            submission_retention_value=submission_retention_value,
            submission_retention_unit=submission_retention_unit,
            closes_at=closes_at,
            closed_text=closed_text,
            max_submissions_count=max_submissions_count,
            max_submissions_reached_text=max_submissions_reached_text,
            auto_save=auto_save,
            auto_focus=auto_focus,
            enable_partial_submissions=enable_partial_submissions,
            editable_submissions=editable_submissions,
            editable_submissions_button_text=editable_submissions_button_text,
            password=password,
            use_captcha=use_captcha,
            captcha_provider=captcha_provider,
            can_be_indexed=can_be_indexed,
            seo_meta=seo_meta,
            custom_code=custom_code,
            database_fields_update=database_fields_update,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    async def delete_form(self, id: float, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a form. Requires `forms-write`.

        Parameters
        ----------
        id : float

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
            await client.forms.delete_form(
                id=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_form(id, request_options=request_options)
        return _response.data
