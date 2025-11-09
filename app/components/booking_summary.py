import reflex as rx
from app.states.booking_state import BookingState


def summary_item(
    label: str, value: rx.Var[str], is_total: bool = False
) -> rx.Component:
    return rx.el.div(
        rx.el.p(label, class_name="text-gray-500 font-medium"),
        rx.el.p(
            value,
            class_name=rx.cond(
                is_total,
                "font-bold text-lg text-gray-900",
                "font-semibold text-gray-800",
            ),
        ),
        class_name="flex justify-between items-center py-3",
    )


def booking_summary() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Booking Summary",
            class_name="text-xl font-bold text-gray-900 border-b pb-4 mb-4",
        ),
        rx.el.div(
            summary_item(
                "Service:",
                rx.cond(
                    BookingState.has_selected_service,
                    BookingState.selected_service["name"],
                    "Not selected",
                ),
            ),
            summary_item(
                "Date:",
                rx.cond(
                    BookingState.selected_date,
                    BookingState.selected_date,
                    "Not selected",
                ),
            ),
            summary_item(
                "Time:",
                rx.cond(
                    BookingState.selected_time,
                    BookingState.selected_time,
                    "Not selected",
                ),
            ),
            rx.cond(
                BookingState.booking_step > 2,
                rx.el.div(
                    rx.el.div(class_name="border-t my-2"),
                    summary_item(
                        "Name:", rx.cond(BookingState.name, BookingState.name, "-")
                    ),
                    summary_item(
                        "Email:", rx.cond(BookingState.email, BookingState.email, "-")
                    ),
                ),
            ),
            rx.el.div(class_name="border-t my-2"),
            summary_item("Total:", BookingState.selected_service_price, is_total=True),
            class_name="space-y-1",
        ),
        rx.el.button(
            BookingState.next_button_text,
            rx.icon("arrow-right", class_name="ml-2"),
            on_click=rx.cond(
                BookingState.booking_step == 4,
                BookingState.confirm_booking,
                BookingState.next_step,
            ),
            disabled=~BookingState.next_button_enabled,
            class_name="w-full mt-6 bg-violet-600 text-white font-semibold py-3 px-4 rounded-xl shadow-md hover:bg-violet-700 transition-all duration-300 disabled:bg-gray-300 disabled:cursor-not-allowed flex items-center justify-center",
        ),
        class_name="bg-white p-6 rounded-2xl shadow-lg border border-gray-100 h-fit lg:w-96",
    )