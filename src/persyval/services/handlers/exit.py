from prompt_toolkit.shortcuts import yes_no_dialog

from persyval.exceptions.main import InvalidCommandError
from persyval.services.handlers_base.handler_base import HandlerBase
from persyval.services.handlers_base.handler_output import HandlerOutput
from persyval.utils.convert_command_part_to_bool import convert_command_part_to_bool
from persyval.utils.format import render_canceled_message, render_good_message


class ExitIHandler(
    HandlerBase,
):
    def _handler(self) -> HandlerOutput | None:
        if len(self.args) > 1:
            msg = "Invalid number of arguments."
            raise InvalidCommandError(msg)

        is_force = convert_command_part_to_bool(self.args[0]) if self.args else None

        if is_force is None:
            is_force = yes_no_dialog(
                title="Exit",
                text="Are you sure you want to exit?",
            ).run()

        if not is_force:
            render_canceled_message(
                self.console,
                "I'm glad that you decided to stay with me.",
            )
            return None

        render_good_message(self.console, "Goodbye!", "Exit")
        return HandlerOutput(is_exit=True)
