import reflex as rx
from app.states.booking_state import BookingState, Booking


def status_badge(status: rx.Var[str]) -> rx.Component:
    return rx.el.div(
        status,
        class_name=rx.match(
            status,
            (
                "Confirmed",
                "px-2 py-1 text-xs font-medium text-green-700 bg-green-100 rounded-full w-fit",
            ),
            (
                "In Progress",
                "px-2 py-1 text-xs font-medium text-blue-700 bg-blue-100 rounded-full w-fit",
            ),
            (
                "Completed",
                "px-2 py-1 text-xs font-medium text-gray-700 bg-gray-100 rounded-full w-fit",
            ),
            (
                "Cancelled",
                "px-2 py-1 text-xs font-medium text-red-700 bg-red-100 rounded-full w-fit",
            ),
            "px-2 py-1 text-xs font-medium text-yellow-700 bg-yellow-100 rounded-full w-fit",
        ),
    )


def booking_row(booking: Booking) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.div(booking["service"]["name"], class_name="font-medium"),
            rx.el.div(
                f"${booking['service']['price']:.2f}",
                class_name="text-sm text-gray-500",
            ),
            class_name="py-4 px-6",
        ),
        rx.el.td(
            rx.el.div(booking["name"], class_name="font-medium"),
            rx.el.div(booking["email"], class_name="text-sm text-gray-500"),
            class_name="py-4 px-6",
        ),
        rx.el.td(booking["date"], class_name="py-4 px-6 text-sm text-gray-600"),
        rx.el.td(booking["time"], class_name="py-4 px-6 text-sm text-gray-600"),
        rx.el.td(status_badge(booking["status"]), class_name="py-4 px-6"),
        rx.el.td(
            rx.el.button(
                rx.icon("trash-2", class_name="h-4 w-4"),
                on_click=lambda: BookingState.delete_booking(booking["id"]),
                class_name="text-red-500 hover:text-red-700",
            ),
            class_name="py-4 px-6 text-right",
        ),
        class_name="border-b border-gray-200 bg-white hover:bg-gray-50",
    )


def bookings_page() -> rx.Component:
    return rx.el.main(
        rx.el.div(
            rx.el.div(
                rx.el.a(
                    rx.icon("arrow-left", class_name="h-4 w-4 mr-2"),
                    "Back to Booking",
                    href="/",
                    class_name="flex items-center text-sm font-semibold text-gray-600 hover:text-violet-600 mb-6",
                ),
                rx.el.h1(
                    "My Bookings",
                    class_name="text-3xl font-extrabold text-gray-900 tracking-tight",
                ),
                class_name="flex items-center justify-between",
            ),
            rx.cond(
                BookingState.bookings.length() > 0,
                rx.el.div(
                    rx.el.table(
                        rx.el.thead(
                            rx.el.tr(
                                rx.el.th(
                                    "Service",
                                    class_name="py-3 px-6 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Customer",
                                    class_name="py-3 px-6 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Date",
                                    class_name="py-3 px-6 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Time",
                                    class_name="py-3 px-6 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Status",
                                    class_name="py-3 px-6 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th("", class_name="py-3 px-6"),
                            ),
                            class_name="bg-gray-50",
                        ),
                        rx.el.tbody(rx.foreach(BookingState.bookings, booking_row)),
                        class_name="min-w-full divide-y divide-gray-200 table-auto",
                    ),
                    class_name="mt-8 rounded-xl border border-gray-200 overflow-hidden",
                ),
                rx.el.div(
                    rx.el.p("You have no bookings yet.", class_name="text-gray-500"),
                    rx.el.a(
                        "Make a new booking",
                        href="/",
                        class_name="mt-2 font-semibold text-violet-600 hover:underline",
                    ),
                    class_name="mt-8 text-center p-8 bg-white rounded-xl border border-dashed",
                ),
            ),
            class_name="max-w-6xl mx-auto p-4 sm:p-6 lg:p-8",
        ),
        class_name="font-['Lato'] bg-gray-50 min-h-screen",
    )