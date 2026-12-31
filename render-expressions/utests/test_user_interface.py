## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import unittest

## personal
from huginn import manage_cli

## local
from bragi import user_interface

##
## === TEST SUITE
##


class TestCommandTable_Groups(unittest.TestCase):

    def test_every_cmd_is_in_a_group(
        self,
    ) -> None:
        listed_cmds = user_interface.COMMAND_LINE_TOOL.all_cmds
        module_values: list[object] = list(vars(user_interface).values())
        for value in module_values:
            if isinstance(value, manage_cli.Command):
                self.assertIn(value, listed_cmds, value.name)


##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
