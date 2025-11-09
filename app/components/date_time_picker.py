import reflex as rx
from app.states.booking_state import BookingState


def date_button(date: str) -> rx.Component:
    is_selected = BookingState.selected_date == date
    return rx.el.button(
        date,
        on_click=lambda: BookingState.select_date(date),
        class_name=rx.cond(
            is_selected,
            "p-3 rounded-lg bg-violet-600 text-white font-semibold shadow-lg",
            "p-3 rounded-lg bg-white hover:bg-gray-100 font-semibold text-gray-700 border border-gray-200",
        ),
    )


def time_button(time: str) -> rx.Component:
    is_selected = BookingState.selected_time == time
    return rx.el.button(
        time,
        on_click=lambda: BookingState.select_time(time),
        class_name=rx.cond(
            is_selected,
            "p-3 w-full rounded-lg bg-violet-600 text-white font-semibold shadow-lg",
            "p-3 w-full rounded-lg bg-white hover:bg-gray-100 font-semibold text-gray-700 border border-gray-200",
        ),
    )


def date_time_picker() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "2. Select Date & Time", class_name="text-2xl font-bold text-gray-900 mb-6"
        ),
        rx.el.div(
            rx.el.h3("Date", class_name="text-lg font-semibold text-gray-800 mb-3"),
            rx.el.div(
                rx.foreach(BookingState.available_dates, date_button),
                class_name="flex flex-wrap gap-2 mb-8",
            ),
            rx.el.h3("Time", class_name="text-lg font-semibold text-gray-800 mb-3"),
            rx.el.div(
                rx.foreach(BookingState.available_times, time_button),
                class_name="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2",
            ),
            class_name="space-y-4",
        ),
        rx.el.button(
            "Back to Services",
            on_click=BookingState.previous_step,
            class_name="mt-8 text-sm text-gray-600 hover:text-violet-600 font-semibold",
        ),
        class_name="w-full",
    )