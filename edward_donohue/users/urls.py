from django.urls import path

from edward_donohue.users.views import (
    user_detail_view,
    user_redirect_view,
    user_update_view,

    market_view,
    pool_list,
    edit_fullname,

    subscribe_to_pool,
    unsubscribe_to_pool,
)

app_name = "users"
urlpatterns = [
    path("~redirect/", view=user_redirect_view, name="redirect"),
    path("~update/", view=user_update_view, name="update"),
    path("<int:pk>/", view=user_detail_view, name="detail"),
    path("market-analysis/", view=market_view, name="market"),
    path("investment-pools/", view=pool_list, name="pools"),
    path("edit-fullname/", view=edit_fullname, name="edit"),
    path("subscribe/<int:pk>/", view=subscribe_to_pool, name="subscribe_to_pool"),
    path("unsubscribe/<int:pk>/", view=unsubscribe_to_pool, name="unsubscribe_to_pool"),
]
