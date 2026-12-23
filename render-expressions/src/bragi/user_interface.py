## { MODULE

##
## === DEPENDENCIES
##

## personal
from huginn import (
    cmd_args,
    manage_cli,
    manage_log,
)

## local
from bragi import image_settings, input_value_types
from bragi.cmds import render

##
## === COMMAND TABLE
##

COMMAND_LINE_TOOL = manage_cli.CommandLineTool(
    name="bragi",
    description="render LaTeX into images for slides",
    cmd_groups=[
        manage_cli.CommandGroup(
            title="Render",
            cmds=[
                manage_cli.Command(
                    name="render",
                    description="render a `.tex` file into an image next to it, with the modules listed in the `bragi.toml` beside it",
                    fn=render.render,
                    args=[
                        cmd_args.PositionalArgument(
                            param_name="source_path",
                            description="a `.tex` file written as in a paper, without a preamble, e.g. `energy.tex`",
                            input_value_type=input_value_types.InputValueTypes.PATH,
                        ),
                        cmd_args.NamedArgument(
                            long_arg_name="format",
                            description="svg, pdf, or png; svg when not given",
                            input_value_type=input_value_types.InputValueTypes.IMAGE_FORMAT,
                            default_value=image_settings.ImageFormat.SVG,
                        ),
                    ],
                ),
            ],
        ),
    ],
)

##
## === ENTRY POINT
##


def main() -> None:
    log_file_path = manage_log.get_home_log_file_path(tool_name=COMMAND_LINE_TOOL.name)
    manage_log.set_log_file_path(log_file_path=log_file_path)
    manage_cli.run_cli(command_line_tool=COMMAND_LINE_TOOL)


## } MODULE
