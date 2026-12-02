from dataclasses import dataclass

from d42 import schema
import vedro

from uber_compose.vedro_plugin.base_structures.common_json_cli import CommandResult


@dataclass
class ExtendedCommandResult(CommandResult):
    tags: list = None
    details: dict = None
    description: str = ''


class Scenario(vedro.Scenario):
    subject = 'CommandResult.__str__ formats custom fields like standard fields'

    def given_extended_command_result_with_complex_fields(self):
        self.result = ExtendedCommandResult(
            stdout=[],
            stderr=[],
            cmd='test-command',
            env={},
            exit_code=0,
            tags=['first', 'second'],
            details={'first': 1, 'second': 2, 'third': 3},
            description='first line\nsecond line',
        )

    def when_user_converts_to_string(self):
        self.result_str = str(self.result)

    def then_it_should_format_custom_fields_with_nesting(self):
        expected = """ExtendedCommandResult(
    stdout = [],
    stderr = [],
    cmd = 'test-command',
    env = {},
    exit_code = 0,
    waiting_done_successfully = True,
    tags = [
        'first',
        'second'
    ],
    details = {
        'first': 1,
        'second': 2,
        'third': 3
    },
    description = '''
                  first line
                  second line
                  '''
)"""
        assert self.result_str == schema.str % expected
