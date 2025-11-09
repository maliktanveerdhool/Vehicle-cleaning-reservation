import reflex as rx
from app.states.booking_state import BookingState


def service_card(service: dict) -> rx.Component:
    is_selected = (BookingState.selected_service != None) & (
        BookingState.selected_service["name"] == service["name"]
    )
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(service["icon"], class_name="w-6 h-6 text-violet-600"),
                class_name="h-12 w-12 flex items-center justify-center bg-violet-100 rounded-full mb-4",
            ),
            rx.el.div(
                rx.el.h3(service["name"], class_name="font-bold text-lg text-gray-900"),
                rx.el.p(
                    f"${service['price']:.2f}",
                    class_name="font-semibold text-violet-600",
                ),
                class_name="flex justify-between items-center",
            ),
            rx.el.p(service["description"], class_name="text-gray-500 text-sm mt-2"),
        ),
        on_click=lambda: BookingState.select_service(service),
        class_name=rx.cond(
            is_selected,
            "p-6 rounded-2xl border-2 border-violet-600 bg-violet-50 shadow-lg cursor-pointer transition-all duration-300 transform scale-105",
            "p-6 rounded-2xl border border-gray-200 bg-white hover:shadow-md hover:border-gray-300 cursor-pointer transition-all duration-300",
        ),
    )


def service_selection() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "1. Select a Service", class_name="text-2xl font-bold text-gray-900 mb-6"
        ),
        rx.el.div(
            rx.foreach(BookingState.services, service_card),
            class_name="grid grid-cols-1 md:grid-cols-2 gap-4",
        ),
        rx.el.button(
            "Clear Selection",
            on_click=BookingState.reset_selection,
            class_name="mt-6 text-sm text-gray-600 hover:text-violet-600 font-semibold",
        ),
        class_name="w-full",
    )