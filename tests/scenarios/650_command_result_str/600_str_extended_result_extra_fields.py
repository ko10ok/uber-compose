from dataclasses import dataclass

from d42 import schema
import vedro

from uber_compose.vedro_plugin.base_structures.common_json_cli import CommandResult


@dataclass
class ExtendedCommandResult(CommandResult):
    extra_param: str = ''
    complex_extra_param: dict = None


class Scenario(vedro.Scenario):
    subject = 'CommandResult.__str__ renders custom fields without overriding __str__'

    def given_extended_command_result(self):
        self.result = ExtendedCommandResult(
            stdout=['log'],
            stderr=[],
            cmd='test-command',
            env={'VAR': 'value'},
            exit_code=0,
            extra_param='custom_extra_value',
            complex_extra_param={'key': 'value'},
        )

    def when_user_converts_to_string(self):
        self.result_str = str(self.result)

    def then_it_should_render_each_custom_field(self):
        expected = """ExtendedCommandResult(
    stdout = ['log'],
    stderr = [],
    cmd = 'test-command',
    env = {'VAR': 'value'},
    exit_code = 0,
    waiting_done_successfully = True,
    extra_param = 'custom_extra_value',
    complex_extra_param = {'key': 'value'}
)"""
        assert self.result_str == schema.str % expected
