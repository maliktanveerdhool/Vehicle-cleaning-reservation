import reflex as rx
from app.states.admin_state import AdminState


def stat_card(label: str, value: rx.Var[str | int], icon: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(rx.icon(icon, class_name="h-6 w-6 text-gray-400"), class_name=""),
        rx.el.div(
            rx.el.p(label, class_name="text-sm font-medium text-gray-500"),
            rx.el.p(value, class_name="text-3xl font-bold text-gray-900"),
            class_name="mt-2",
        ),
        class_name="bg-white p-6 rounded-2xl shadow-lg border border-gray-100 flex flex-col justify-between",
    )


def revenue_chart() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Revenue by Service", class_name="text-xl font-bold text-gray-900 mb-4"
        ),
        rx.recharts.bar_chart(
            rx.recharts.cartesian_grid(vertical=False, class_name="opacity-50"),
            rx.recharts.graphing_tooltip(cursor=False),
            rx.recharts.x_axis(data_key="name", tick_line=False, axis_line=False),
            rx.recharts.y_axis(tick_line=False, axis_line=False),
            rx.recharts.bar(data_key="revenue", fill="#8b5cf6", radius=[4, 4, 0, 0]),
            data=AdminState.revenue_by_service,
            height=300,
            class_name="font-sans",
        ),
        class_name="bg-white p-6 rounded-2xl shadow-lg border border-gray-100",
    )


def bookings_chart() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Bookings Over Time", class_name="text-xl font-bold text-gray-900 mb-4"
        ),
        rx.recharts.area_chart(
            rx.recharts.cartesian_grid(vertical=False, class_name="opacity-50"),
            rx.recharts.graphing_tooltip(cursor=False),
            rx.recharts.x_axis(data_key="date", tick_line=False, axis_line=False),
            rx.recharts.y_axis(tick_line=False, axis_line=False),
            rx.recharts.area(
                data_key="count",
                type_="natural",
                stroke="#8b5cf6",
                fill="#8b5cf6",
                fill_opacity=0.3,
                stroke_width=2,
            ),
            data=AdminState.bookings_over_time,
            height=300,
            class_name="font-sans",
        ),
        class_name="bg-white p-6 rounded-2xl shadow-lg border border-gray-100",
    )