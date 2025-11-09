import reflex as rx
from app.states.booking_state import BookingState


def form_input(
    label: str,
    placeholder: str,
    value: rx.Var[str],
    type: str,
    on_change: rx.event.EventHandler,
) -> rx.Component:
    return rx.el.div(
        rx.el.label(label, class_name="text-sm font-medium text-gray-700 mb-1"),
        rx.el.input(
            placeholder=placeholder,
            type=type,
            on_change=on_change,
            class_name="w-full px-3 py-2 rounded-lg border border-gray-300 focus:outline-none focus:ring-2 focus:ring-violet-500",
            default_value=value,
        ),
        class_name="w-full",
    )


def customer_form() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "3. Enter Your Details", class_name="text-2xl font-bold text-gray-900 mb-6"
        ),
        rx.el.div(
            form_input(
                "Full Name",
                "John Doe",
                BookingState.name,
                "text",
                BookingState.set_name,
            ),
            form_input(
                "Email Address",
                "john.doe@example.com",
                BookingState.email,
                "email",
                BookingState.set_email,
            ),
            form_input(
                "Phone Number",
                "(123) 456-7890",
                BookingState.phone,
                "tel",
                BookingState.set_phone,
            ),
            class_name="space-y-4",
        ),
        rx.el.button(
            "Back to Date & Time",
            on_click=BookingState.previous_step,
            class_name="mt-8 text-sm text-gray-600 hover:text-violet-600 font-semibold",
        ),
        class_name="w-full",
    )


def confirmation_view() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "4. Confirm Your Booking",
            class_name="text-2xl font-bold text-gray-900 mb-6",
        ),
        rx.el.div(
            rx.el.p(
                "Please review your booking details below. Click 'Complete Booking' to confirm."
            ),
            class_name="bg-violet-50 border-l-4 border-violet-500 text-violet-800 p-4 rounded-lg mb-6",
        ),
        rx.el.button(
            "Back to Your Details",
            on_click=BookingState.previous_step,
            class_name="mt-8 text-sm text-gray-600 hover:text-violet-600 font-semibold",
        ),
        class_name="w-full",
    )