import reflex as rx
from app.states.booking_state import BookingState
from app.components.service_selection import service_selection
from app.components.booking_summary import booking_summary
from app.components.date_time_picker import date_time_picker
from app.components.customer_form import customer_form, confirmation_view
from app.pages.bookings_page import bookings_page
from app.pages.admin_page import admin_page


def index() -> rx.Component:
    return rx.el.main(
        rx.el.div(
            rx.el.div(
                rx.icon("calendar-check", class_name="h-10 w-10 text-violet-600"),
                rx.el.h1(
                    "Car Wash Booking",
                    class_name="text-3xl font-extrabold text-gray-900 tracking-tight",
                ),
                rx.el.div(
                    rx.el.a(
                        rx.icon("book-marked", class_name="h-5 w-5 mr-2"),
                        "View Bookings",
                        href="/bookings",
                        class_name="flex items-center px-3 py-2 bg-white border border-gray-300 rounded-lg text-sm font-semibold text-gray-700 hover:bg-gray-50 transition-colors",
                    ),
                    rx.el.a(
                        rx.icon("shield-check", class_name="h-5 w-5 mr-2"),
                        "Admin Panel",
                        href="/admin",
                        class_name="flex items-center px-3 py-2 bg-white border border-gray-300 rounded-lg text-sm font-semibold text-gray-700 hover:bg-gray-50 transition-colors",
                    ),
                    class_name="ml-auto flex items-center gap-2",
                ),
                class_name="flex items-center gap-4 mb-10 w-full",
            ),
            rx.el.div(
                rx.el.div(
                    rx.match(
                        BookingState.booking_step,
                        (1, service_selection()),
                        (2, date_time_picker()),
                        (3, customer_form()),
                        (4, confirmation_view()),
                        rx.el.div("Booking complete!"),
                    ),
                    class_name="flex-grow",
                ),
                rx.el.div(booking_summary(), class_name="lg:ml-12 mt-8 lg:mt-0"),
                class_name="flex flex-col lg:flex-row",
            ),
            class_name="max-w-6xl mx-auto p-4 sm:p-6 lg:p-8",
        ),
        class_name="font-['Lato'] bg-gray-50 min-h-screen",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700;900&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index)
app.add_page(bookings_page, route="/bookings")
app.add_page(admin_page, route="/admin")