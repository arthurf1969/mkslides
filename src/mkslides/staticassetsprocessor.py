import logging
from pathlib import Path

from mkslides.config import StaticAsset

logger = logging.getLogger(__name__)


class StaticAssetsProcessor:
    def __init__(
        self,
        static_assets: list[StaticAsset],
        output_path: Path,
        strict: bool,
    ) -> None:
        self.__static_assets = static_assets
        self.output_path = output_path
        self.strict = strict


    def process(self) -> None:
        for asset in self.__static_assets:
            self.__copy_static_assets(asset)    

    def __copy_static_assets(
        self,
        static_assets: StaticAsset,
    ) -> None:
        logger.info(f"Processing static asset: {static_assets}")
        pass
        # for asset in static_assets:
        #     src = asset.src
        #     dest = asset.dest if asset.dest else ""

        #     files = asset.files if "files" in asset and asset.files else ["*"]

        #     if get_url_type(src) == URLType.RELATIVE:
        #         try:
        #             src_path = Path(src).resolve(strict=True)
        #             if not src_path.is_dir():
        #                 logger.error(
        #                     f"Static asset source '{src_path}' is not a directory, skipped!",
        #                 )
        #                 continue

        #             dest_path = self.output_directory_path / dest
        #             for pattern in files:
        #                 for item in src_path.glob(pattern):
        #                     if item.is_file():
        #                         relative_item_path = item.relative_to(src_path)
        #                         self.__copy_to_output(
        #                             item,
        #                             dest_path / relative_item_path,
        #                         )
        #         except FileNotFoundError as e:
        #             message = f"Static asset source directory '{src}' not found."
        #             if self.strict:
        #                 # https://docs.astral.sh/ruff/rules/raise-without-from-inside-except/
        #                 raise FileNotFoundError(message) from e
        #             logger.warning(message)
        #     else:
        #         logger.error(
        #             f"Static asset source '{src}' is not a relative path, skipped!",
        #         )   