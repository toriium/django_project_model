from django import template
from django.urls import reverse
from pydantic import BaseModel

register = template.Library()


class NavItem(BaseModel):
    label: str
    icon: str
    url_path: str | None = None
    url_name: str | None = None
    new_tab: bool = False

    def href(self):
        if self.url_name:
            return reverse(self.url_name)
        return self.url_path


class NavGroup(NavItem):
    nav_items_list: list[NavItem]


class Icons:
    HOME = "bi-house"
    TABLES = "bi-database"
    BOOKS = "bi-book"
    PEOPLE = "bi-people"
    DJANGO_ADMIN = "bi-gear"
    PUBLIC_PAGE = "bi-globe"
    TEST_404 = "bi-exclamation-triangle"
    TEST_500 = "bi-exclamation-octagon"
    TEST_FETCH = "bi-cloud-arrow-down"
    TEST_POST = "bi-send"
    TEST_WEBSOCKET = "bi-broadcast"
    AUTHORS = "bi-person-badge"
    SEARCH_BAR = "bi-search"
    MARKDOWN_TEXT = "bi-markdown"


@register.simple_tag
def get_nav_items() -> list[NavItem | NavGroup]:
    home_nav = NavItem(
        label="Home",
        icon=Icons.HOME,
        url_name="home",
    )
    tables_children = [
        NavItem(
            label="Books",
            icon=Icons.BOOKS,
            url_name="books_table",
        ),
        NavItem(
            label="Books Grid",
            icon=Icons.BOOKS,
            url_name="books_grid",
        ),
        NavItem(
            label="People",
            icon=Icons.PEOPLE,
            url_name="people_table",
        ),
        NavItem(
            label="Multi Table",
            icon=Icons.TABLES,
            url_name="multi_table",
        ),
        NavItem(
            label="Simple Table",
            icon=Icons.TABLES,
            url_name="simple_table",
        ),
        NavItem(
            label="Authors",
            icon=Icons.AUTHORS,
            url_name="authors_table",
        ),
        NavItem(
            label="Autofilter Table",
            icon=Icons.TABLES,
            url_name="autofilter_table",
        ),
    ]
    tables_nav = NavGroup(
        label="Tables",
        icon=Icons.TABLES,
        nav_items_list=tables_children,
    )
    django_admin_nav = NavItem(
        label="Django Admin",
        icon=Icons.DJANGO_ADMIN,
        url_path="/admin/",
        new_tab=True,
    )
    public_page_nav = NavItem(
        label="Public Page",
        icon=Icons.PUBLIC_PAGE,
        url_name="public",
    )
    test_404_nav = NavItem(
        label="Test 404",
        icon=Icons.TEST_404,
        url_name="trigger_404",
    )
    test_500_nav = NavItem(
        label="Test 500",
        icon=Icons.TEST_500,
        url_name="trigger_500",
    )
    test_fetch_nav = NavItem(
        label="Test Fetch",
        icon=Icons.TEST_FETCH,
        url_name="test_fetch",
    )
    test_post_nav = NavItem(
        label="Test Post",
        icon=Icons.TEST_POST,
        url_name="test_post",
    )
    test_websocket_nav = NavItem(
        label="Test WebSocket",
        icon=Icons.TEST_WEBSOCKET,
        url_name="test_websocket",
    )
    search_bar_nav = NavItem(
        label="Search Bar",
        icon=Icons.SEARCH_BAR,
        url_name="search_bar_example",
    )
    markdown_text_nav = NavItem(
        label="Markdown Text",
        icon=Icons.MARKDOWN_TEXT,
        url_name="markdown_text_example",
    )
    return [
        home_nav,
        tables_nav,
        django_admin_nav,
        public_page_nav,
        test_404_nav,
        test_500_nav,
        test_fetch_nav,
        test_post_nav,
        test_websocket_nav,
        search_bar_nav,
        markdown_text_nav,
    ]


@register.simple_tag(takes_context=True)
def nav_active_class(context, href):
    if href and context["request"].path == href:
        return "active bg-primary text-white"
    return "text-light"
