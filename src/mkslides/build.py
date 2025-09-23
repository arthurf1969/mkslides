import logging
from pathlib import Path

from omegaconf import DictConfig

from mkslides.markupgenerator import MarkupGenerator
from mkslides.staticassetsprocessor import StaticAssetsProcessor

logger = logging.getLogger(__name__)


def build(
    config: DictConfig,
    input_path: Path,
    output_path: Path,
    strict: bool,
) -> None:
    markup_generator = MarkupGenerator(config, output_path, strict)
    markup_generator.create_or_clear_output_directory()
    markup_generator.process_markdown(input_path)

    if not config.internal.config_path.is_file():
        raise ValueError(
            f"Configuration file path '{config.internal.config_path}' is not a file.",
        )
    
    in_path = config.internal.config_path.parent
    static_assets_processor = StaticAssetsProcessor(in_path, output_path, strict)
    static_assets_processor.process(config.staticAssets)
