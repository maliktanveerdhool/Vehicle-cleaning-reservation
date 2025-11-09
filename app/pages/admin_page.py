import reflex as rx
from app.states.booking_state import BookingState, Booking
from app.states.admin_state import AdminState
from app.components.admin_components import stat_card, revenue_chart, bookings_chart
from app.pages.bookings_page import status_badge, booking_row


def admin_page() -> rx.Component:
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
                    "Admin Dashboard",
                    class_name="text-3xl font-extrabold text-gray-900 tracking-tight",
                ),
                class_name="flex items-center justify-between",
            ),
            rx.el.div(
                stat_card("Total Revenue", AdminState.total_revenue, "dollar-sign"),
                stat_card("Total Bookings", AdminState.total_bookings, "book-marked"),
                stat_card("Pending Bookings", AdminState.pending_bookings, "clock"),
                stat_card(
                    "Completed Bookings", AdminState.completed_bookings, "check-circle"
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mt-8",
            ),
            rx.el.div(
                revenue_chart(),
                bookings_chart(),
                class_name="grid grid-cols-1 lg:grid-cols-2 gap-6 mt-6",
            ),
            rx.el.div(
                rx.el.h3(
                    "All Bookings",
                    class_name="text-xl font-bold text-gray-900 mb-4 mt-8",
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
                        class_name="mt-4 rounded-xl border border-gray-200 overflow-hidden",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "There are no bookings yet.", class_name="text-gray-500"
                        ),
                        class_name="mt-8 text-center p-8 bg-white rounded-xl border border-dashed",
                    ),
                ),
            ),
            class_name="max-w-7xl mx-auto p-4 sm:p-6 lg:p-8",
        ),
        class_name="font-['Lato'] bg-gray-50 min-h-screen",
    )