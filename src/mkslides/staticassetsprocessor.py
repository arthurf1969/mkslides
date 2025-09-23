import logging
from pathlib import Path
import shutil

from mkslides.config import StaticAsset

logger = logging.getLogger(__name__)


class StaticAssetsProcessor:
    def __init__(
        self,
        in_path: Path,
        out_path: Path,
        strict: bool,
    ) -> None:
        self.__in_path = in_path.resolve(strict=False)
        self.__out_path = out_path.resolve(strict=False)
        self.__strict = strict


    def process(self, static_assets: list[StaticAsset]) -> None:
        for asset in static_assets:
            self.__copy_static_assets(asset)    

    def __copy_static_assets(
        self,
        static_assets: StaticAsset,
    ) -> None:
        out_path = self.__out_path.joinpath(static_assets.dest).resolve(strict=False)
        in_path = self.__in_path.joinpath(static_assets.src).resolve(strict=False)

        logger.info("Processing static asset(s) - {recursive}copying from {in_path} to {out_path}".format(
            recursive="recursively " if static_assets.recursive else "",
            in_path=str(in_path)[len(str(self.__in_path)):] if in_path.is_relative_to(self.__in_path) else in_path,
            out_path=str(out_path)[len(str(self.__in_path)):] if out_path.is_relative_to(self.__in_path) else out_path,
        ))

        shutil.copytree(in_path, out_path, dirs_exist_ok=True)
        # , symlinks=False, ignore_dangling_symlinks=True
        # ignore=None, copy_function=copy2, 
        # for cur_dir, dirs, files in in_path.walk(top_down=True, on_error=None, follow_symlinks=False):
        #     for file in files:
        #         logger.info(f"Copying static asset file {file}")
        #         src_file_path = Path(cur_dir).joinpath(file)
        #         dest_file_path = out_path.joinpath(file)
        #         logger.info("Copying static asset file:")
        #         logger.info(f"   from: {src_file_path}")
        #         logger.info(f"   to: {dest_file_path}")
        #         dest_file_path.parent.mkdir(parents=True, exist_ok=True)
        #         shutil.copy(src_file_path, dest_file_path)

        # shutil.copytree(in_path, out_path, dirs_exist_ok=True)
        # shutil.copyfile(in_path, out_path)
        #out_path.parent.mkdir(parents=True, exist_ok=True)

        # logger.info(f"Processing static asset: {static_assets} - from {in_path} to {out_path}")
        # logger.info(f"Current dir: {cur_walk[0]}, dirs: {cur_walk[1]}, files: {cur_walk[2]}")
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