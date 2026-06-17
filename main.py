import json
from pathlib import Path
from src.engine import SalesDataEngine
from src.logger import logger


def main():
    logger.info("🚀 正在启动数据处理引擎...")
    base_path = Path(__file__).resolve().parent

    # 读取 JSON 配置文件
    config_file = base_path / "config" / "settings.json"
    # 打开配置文件，并转为字典
    with open(config_file, "r", encoding="utf-8") as f:
        config = json.load(f)
    logger.info(f"✅ 成功加载配置文件！当前运行环境: {config['system']['env']}")

    # 查询待清洗文件动态路径
    data_path = config["paths"]["raw_dir"]
    file_path = base_path / data_path
    csv_files = list(file_path.glob("*.csv"))
        
    if not csv_files:
        logger.error("❌ 致命错误：在 raw 目录下未找到任何 CSV 文件！引擎终止启动。")
        return
    
    # 1. 读取基础输出路径，并确保 output 根目录存在（放在循环外面，只需执行一次）
    output_config = config["paths"]["output_dir"]
    output_path = base_path / output_config
    output_path.mkdir(parents=True, exist_ok=True)

    # 2. 遍历储存路径的列表csv_files
    for csv_file in csv_files:
        logger.info(f"⏳ 正在处理文件: {csv_file.name}")

        try:
            # 实例化引擎获取数据字典
            engine = SalesDataEngine(file_path=csv_file)
            reports_dict = engine.data_engine()

            # 根据所读取的csv文件名生成文件夹并用于储存处理过的文件
            file_exclusive_folder = output_path / csv_file.stem
            file_exclusive_folder.mkdir(parents=True, exist_ok=True)

            # 导出报表
            for report_name, df in reports_dict.items():
                final_excel_file = file_exclusive_folder / f"{report_name}.xlsx"
                df.to_excel(final_excel_file, index=False)
                logger.info(f"  └── 打印成功: {final_excel_file.name}")

            logger.info(f"✅ 文件 {csv_file.name} 所有报表导出完毕！\n")

        except Exception as e:
            # 拦截错误，打印红字日志，但不终止程序！让循环继续处理下一个文件！
            logger.error(f"❌ 处理文件 {csv_file.name} 时发生严重错误跳过: {e}\n")
            continue


if __name__ == "__main__":
    main()
