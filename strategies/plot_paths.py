# -*- coding: utf-8 -*-
"""plot_paths — 统一产物归档路径(按当前日期落盘 reports/)

所有图表、CSV 数据与文章产物统一写入 reports/<当天日期>/,与报告 Markdown 同目录:
    - 图表文件名用中文、不带编号,如 A股市场全景.png、市场情绪.png、期货量仓.png
    - 参数化脚本以代码作后缀避免同日覆盖,如 个股技术面_600519.png
    - CSV 数据文件同样写入 reports/YYYYMMDD/,中文命名,如 主要财务指标_600519.csv
    - 报告正文用相对路径 ./<中文名>.png 嵌入图片、./<中文名>.csv 引用数据

用法(strategies/stock、futures 与 global 下的脚本,导入前先把 strategies/ 目录加入 sys.path):
    import os, sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from plot_paths import report_image_path, report_data_path, report_file_path
    out = report_image_path("期货量仓")            # -> reports/20261023/期货量仓.png
    out = report_image_path("个股技术面", code)    # -> reports/20261023/个股技术面_600519.png
    csv = report_data_path("主要财务指标", code)   # -> reports/20261023/主要财务指标_600519.csv
    csv = report_file_path("期货板块快照", "csv")  # -> reports/20261023/期货板块快照.csv
"""

from __future__ import annotations
import datetime as dt
import os

# 仓库根目录(本文件位于 <root>/strategies/),产物始终落盘 <root>/reports/,与运行时 CWD 无关
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def report_dir(date: dt.date | None = None) -> str:
    """当天日期的产物目录 <root>/reports/YYYYMMDD/(自动创建)。"""
    d = date or dt.date.today()
    path = os.path.join(_ROOT, "reports", f"{d:%Y%m%d}")
    os.makedirs(path, exist_ok=True)
    return path
def report_image_path(name: str, aux: str = "", date: dt.date | None = None) -> str:
    """当天日期目录下的中文命名图片路径:reports/YYYYMMDD/<中文名>[_<aux>].png。"""
    stem = f"{name}_{aux}" if aux else name
    return os.path.join(report_dir(date), f"{stem}.png")


def report_file_path(name: str, ext: str = "", date: dt.date | None = None) -> str:
    """当天日期目录下的任意产物:reports/YYYYMMDD/<name><ext>(ext 可带或不带点)。"""
    if ext and not ext.startswith("."):
        ext = "." + ext
    return os.path.join(report_dir(date), f"{name}{ext}")


def report_data_path(name: str, aux: str = "", date: dt.date | None = None) -> str:
    """当天日期目录下的数据文件:reports/YYYYMMDD/<中文名>[_<aux>].csv。"""
    stem = f"{name}_{aux}" if aux else name
    return report_file_path(stem, ".csv", date)
