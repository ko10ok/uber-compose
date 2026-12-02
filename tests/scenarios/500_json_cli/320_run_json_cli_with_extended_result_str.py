from dataclasses import dataclass
from unittest.mock import ANY
from unittest.mock import AsyncMock
from unittest.mock import Mock

from d42 import schema
import vedro

from uber_compose import CommonJsonCli
from uber_compose import ExecLifeCyclePolicy
from uber_compose.helpers.exec_result import ExecResult
from uber_compose.vedro_plugin.base_structures.common_json_cli import CommandResult


@dataclass
class ExtendedCommandResult(CommandResult):
    extra_param: str = ''
    complex_extra_param: dict = None


class Scenario(vedro.Scenario):
    subject = 'CommandResult from CommonJsonCli renders extra params without overriding __str__'

    def given_mocked_client(self):
        self.cli_client_mock = Mock()
        self.result_logs = b'{"level": "info", "message": "done"}'
        self.mock_exec_result = ExecResult(
            stdout=self.result_logs,
            cmd='test_command',
            exit_code=0,
        )
        self.cli_client_mock.exec = AsyncMock(return_value=self.mock_exec_result)

    def given_common_json_cli_with_extended_result(self):
        self.json_cli: CommonJsonCli[ExtendedCommandResult] = CommonJsonCli(
            cli_client=self.cli_client_mock,
            result_factory=ExtendedCommandResult,
        )

    def given_command_parameters(self):
        self.container = 'test_container'
        self.command = 'test-command'
        self.extra_param_value = 'custom_extra_value'

    async def when_user_executes_command_with_extra_params(self):
        self.result = await self.json_cli.exec(
            container=self.container,
            command=self.command,
            command_result_extra={
                'extra_param': self.extra_param_value,
                'complex_extra_param': {'key': 'value'},
            },
        )

    def then_result_should_be_extended_command_result(self):
        assert isinstance(self.result, ExtendedCommandResult)

    def then_rendered_result_should_contain_each_extra_param(self):
        result_str = str(self.result)
        assert result_str == schema.str.contains('extra_param = \'custom_extra_value\'')
        assert result_str == schema.str.contains('complex_extra_param = {\'key\': \'value\'}')

    def then_cli_client_should_be_called_correctly(self):
        self.cli_client_mock.exec.assert_called_once_with(
            container=self.container,
            command=self.command,
            extra_env=None,
            wait=ANY,
            timeout=ANY,
            life_cycle_policy=ExecLifeCyclePolicy(),
        )
