#!/usr/bin/env python3
"""Register 36 chapter source packages (whd1 ch01-19, whd2 ch20/22-37) into 02-sources/.

Copies MinerU-parsed chapter markdown from 文献仓库/02识别结果 into
02-sources/<doc_id>/<ascii_name>.md, writes per-package README.md, and appends
rows to 02-sources/_catalog.md. Idempotent: re-running rewrites identical content.
"""
from __future__ import annotations

import shutil
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
SRC1 = Path("/Users/guoyun/Desktop/知识元分析/文献仓库/02识别结果/世界设计史I")
SRC2 = Path("/Users/guoyun/Desktop/知识元分析/文献仓库/02识别结果/世界设计史II")
OUT = BASE / "02-sources"
TODAY = "2026-11-11"

CIT1 = "维克多·马格林：《世界设计史》第一卷，中译本，江苏凤凰美术出版社"
CIT2 = "维克多·马格林：《世界设计史》第二卷，中译本（出版铭待核；与第一卷同套，江苏凤凰美术出版社）"

# (doc_id, volume, chapter_no, chapter_zh, src_dir, src_file, pkg_file, file_note)
CHAPTERS = [
    ("2020-margolin-whd1-ch01-prehistory", 1, 1, "第1章 史前时代", "5第1章史前时代", "第1章史前时代.md", "ch01-prehistory.md", "史前时代"),
    ("2020-margolin-whd1-ch02-early-civilizations", 1, 2, "第2章 早期文明", "6第2章早期文明", "6第2章早期文明.md", "ch02-early-civilizations.md", "早期文明"),
    ("2020-margolin-whd1-ch03-classical-byzantium", 1, 3, "第3章 古典时期和早期拜占庭", "第3章古典时期和早期拜占庭", "第3章古典时期和早期拜占庭.md", "ch03-classical-byzantium.md", "古典时期和早期拜占庭"),
    ("2020-margolin-whd1-ch04-medieval-europe-islam", 1, 4, "第4章 中世纪欧洲和伊斯兰世界", "第4章中世纪欧洲和伊斯兰世界", "第4章中世纪欧洲和伊斯兰世界.md", "ch04-medieval-europe-islam.md", "中世纪欧洲和伊斯兰世界"),
    ("2020-margolin-whd1-ch05-asia-africa-americas", 1, 5, "第5章 亚洲、非洲和美洲", "第5章亚洲、非洲和美洲", "第5章亚洲、非洲和美洲.md", "ch05-asia-africa-americas.md", "亚洲、非洲和美洲"),
    ("2020-margolin-whd1-ch06-renaissance-ottoman", 1, 6, "第6章 欧洲文艺复兴与奥斯曼帝国", "第6章欧洲文艺复兴与奥斯曼帝国", "第6章欧洲文艺复兴与奥斯曼帝国.md", "ch06-renaissance-ottoman.md", "欧洲文艺复兴与奥斯曼帝国"),
    ("2020-margolin-whd1-ch07-cultural-exchange", 1, 7, "第7章 文化的交汇", "第7章文化的交汇", "第7章文化的交汇.md", "ch07-cultural-exchange.md", "文化的交汇"),
    ("2020-margolin-whd1-ch08-industrial-revolution", 1, 8, "第8章 欧洲与美国的工业革命", "第8章欧洲与美国的工业革命", "第8章欧洲与美国的工业革命.md", "ch08-industrial-revolution.md", "欧洲与美国的工业革命"),
    ("2020-margolin-whd1-ch09-exhibition-era-britain", 1, 9, "第9章 博览会时代：英国", "第9章博览会时代：英国", "第9章博览会时代：英国.md", "ch09-exhibition-era-britain.md", "博览会时代：英国"),
    ("2020-margolin-whd1-ch10-arts-and-crafts", 1, 10, "第10章 手工艺理想与艺术运动：英国及其他地区", "第10章手工艺理想与艺术运动：英国及其他地区", "第10章手工艺理想与艺术运动：英国及其他地区.md", "ch10-arts-and-crafts.md", "手工艺理想与艺术运动"),
    ("2020-margolin-whd1-ch11-exhibition-era-europe", 1, 11, "第11章 博览会时代：英国之外的欧洲", "第11章博览会时代：英国之外的欧洲", "第11章博览会时代：英国之外的欧洲.md", "ch11-exhibition-era-europe.md", "博览会时代：英国之外的欧洲"),
    ("2020-margolin-whd1-ch12-art-nouveau", 1, 12, "第12章 新艺术和装饰的冲动", "第12章新艺术和装饰的冲动", "第12章新艺术和装饰的冲动.md", "ch12-art-nouveau.md", "新艺术和装饰的冲动"),
    ("2020-margolin-whd1-ch13-america", 1, 13, "第13章 美国", "第13章美国", "第13章美国.md", "ch13-america.md", "美国"),
    ("2020-margolin-whd1-ch14-canada-australia-nz", 1, 14, "第14章 加拿大、澳大利亚和新西兰", "第14章加拿大、澳大利亚和新西兰", "第14章加拿大、澳大利亚和新西兰.md", "ch14-canada-australia-nz.md", "加拿大、澳大利亚和新西兰"),
    ("2020-margolin-whd1-ch15-early-industrialization", 1, 15, "第15章 其他各个地区的初步工业化", "第15章其他各个地区的初步工业化", "第15章其他各个地区的初步工业化.md", "ch15-early-industrialization.md", "其他各个地区的初步工业化"),
    ("2020-margolin-whd1-ch16-asia-africa-preindustrial", 1, 16, "第16章 亚非地区及前工业化国家", "第16章亚非地区及前工业化国家", "第16章亚非地区及前工业化国家.md", "ch16-asia-africa-preindustrial.md", "亚非地区及前工业化国家"),
    ("2020-margolin-whd1-ch17-euro-american-modern", 1, 17, "第17章 欧美现代设计", "第17章欧美现代设计", "第17章欧美现代设计.md", "ch17-euro-american-modern.md", "欧美现代设计"),
    ("2020-margolin-whd1-ch18-avant-garde", 1, 18, "第18章 先锋派的艺术与文学", "第18章先锋派的艺术与文学", "第18章先锋派的艺术与文学.md", "ch18-avant-garde.md", "先锋派的艺术与文学"),
    ("2020-margolin-whd1-ch19-world-war-one", 1, 19, "第19章 第一次世界大战", "第19章第一次世界大战", "第19章第一次世界大战.md", "ch19-world-war-one.md", "第一次世界大战"),
    ("2020-margolin-whd2-ch20-soviet-union", 2, 20, "第20章 苏联", "第20章苏联", "第20章苏联.md", "ch20-soviet-union.md", "苏联"),
    ("2020-margolin-whd2-ch22-france", 2, 22, "第22章 法国", "第22章法国", "第22章法国.md", "ch22-france.md", "法国"),
    ("2020-margolin-whd2-ch23-britain", 2, 23, "第23章 英国", "第23章英国", "第23章英国.md", "ch23-britain.md", "英国"),
    ("2020-margolin-whd2-ch24-western-southern-europe", 2, 24, "第24章 西欧与南欧", "第24章西欧与南欧", "第24章西欧与南欧.md", "ch24-western-southern-europe.md", "西欧与南欧"),
    ("2020-margolin-whd2-ch25-central-eastern-europe", 2, 25, "第25章 中欧和东欧", "第25章中欧和东欧", "第25章中欧和东欧.md", "ch25-central-eastern-europe.md", "中欧和东欧"),
    ("2020-margolin-whd2-ch26-scandinavia", 2, 26, "第26章 斯堪的纳维亚", "第26章斯堪的纳维亚", "第26章斯堪的纳维亚.md", "ch26-scandinavia.md", "斯堪的纳维亚"),
    ("2020-margolin-whd2-ch27-italy-germany-ussr-portugal", 2, 27, "第27章 意大利、德国、苏联和葡萄牙", "第27章意大利、德国、苏联和葡萄牙", "第27章意大利、德国、苏联和葡萄牙.md", "ch27-italy-germany-ussr-portugal.md", "意大利、德国、苏联和葡萄牙"),
    ("2020-margolin-whd2-ch28-america", 2, 28, "第28章 美国", "第28章美国", "第28章美国.md", "ch28-america.md", "美国"),
    ("2020-margolin-whd2-ch29-latin-america-cuba-mexico-brazil", 2, 29, "第29章 拉丁美洲：古巴、墨西哥和巴西", "第29章拉丁美洲：古巴、墨西哥和巴西", "第29章拉丁美洲：古巴、墨西哥和巴西.md", "ch29-latin-america-cuba-mexico-brazil.md", "拉丁美洲：古巴、墨西哥和巴西"),
    ("2020-margolin-whd2-ch30-latin-america-chile-argentina", 2, 30, "第30章 拉丁美洲：智利、阿根廷", "第30章拉丁美洲：智利、阿根廷", "第30章拉丁美洲：智利、阿根廷.md", "ch30-latin-america-chile-argentina.md", "拉丁美洲：智利、阿根廷"),
    ("2020-margolin-whd2-ch31-commonwealth", 2, 31, "第31章 英联邦国家：加拿大、澳大利亚和新西兰", "第31章英联邦国家：加拿大、澳大利亚和新西兰", "第31章英联邦国家：加拿大、澳大利亚和新西兰.md", "ch31-commonwealth.md", "英联邦国家"),
    ("2020-margolin-whd2-ch32-near-middle-east", 2, 32, "第32章 近东及中东地区", "第32章近东及中东地区", "第32章近东及中东地区.md", "ch32-near-middle-east.md", "近东及中东地区"),
    ("2020-margolin-whd2-ch33-africa", 2, 33, "第33章 非洲", "第33章非洲", "第33章非洲.md", "ch33-africa.md", "非洲"),
    ("2020-margolin-whd2-ch34-asia-india-burma", 2, 34, "第34章 亚洲：印度、缅甸及其他地区", "第34章亚洲：印度、缅甸及其他地区", "第34章亚洲：印度、缅甸及其他地区.md", "ch34-asia-india-burma.md", "亚洲：印度、缅甸及其他地区"),
    ("2020-margolin-whd2-ch35-asia-china-siam", 2, 35, "第35章 亚洲：中国和暹罗", "第35章亚洲：中国和暹罗", "第35章亚洲：中国和暹罗.md", "ch35-asia-china-siam.md", "亚洲：中国和暹罗"),
    ("2020-margolin-whd2-ch36-asia-japan", 2, 36, "第36章 亚洲：日本", "第36章亚洲：日本", "第36章亚洲：日本.md", "ch36-asia-japan.md", "亚洲：日本"),
    ("2020-margolin-whd2-ch37-world-war-two", 2, 37, "第37章 二战时期", "第37章二战时期", "第37章二战时期.md", "ch37-world-war-two.md", "二战时期"),
]

assert len(CHAPTERS) == 36


def main() -> None:
    catalog_rows = []
    for (doc_id, vol, no, zh, src_dir, src_file, pkg_file, note) in CHAPTERS:
        src_root = SRC1 if vol == 1 else SRC2
        src = src_root / src_dir / src_file
        if not src.exists():
            raise SystemExit(f"missing source: {src}")
        pkg = OUT / doc_id
        pkg.mkdir(parents=True, exist_ok=True)
        dst = pkg / pkg_file
        shutil.copyfile(src, dst)
        lines = dst.read_text(encoding="utf-8-sig").splitlines()
        cit = CIT1 if vol == 1 else CIT2
        readme = f"""# {doc_id}

## 来源身份

- **书籍**：维克多·马格林《世界设计史》第{'一' if vol == 1 else '二'}卷（中译本{'' if vol == 1 else '；出版铭待核，与第一卷同套推定江苏凤凰美术出版社'}）
- **章节**：{zh}
- **解析方式**：MinerU OCR，已切分为 markdown（{len(lines)} 行）

## 文件清单

| 文件 | 说明 |
|---|---|
| `{pkg_file}` | {zh}全文（{note}） |

## 引用格式

{cit}，{zh}。

## 使用记录

- {TODAY}：登记入仓；由 `06-runtime/automation/build_chapters_batch.py` 消费（数据文件 `data/chapters/{doc_id}.yaml`）。
"""
        (pkg / "README.md").write_text(readme, encoding="utf-8")
        catalog_rows.append(f"| `{doc_id}` | 马格林《世界设计史》第{'一' if vol == 1 else '二'}卷{zh}（MinerU 解析文本{'；出版铭待核' if vol == 2 else ''}） | {TODAY} |")

    catalog = OUT / "_catalog.md"
    text = catalog.read_text(encoding="utf-8")
    marker = "\n未复制原项目书籍或全文"
    head, tail = text.split(marker, 1)
    existing = {row.split("`")[1] for row in head.splitlines() if row.startswith("| `")}
    new_rows = [r for r in catalog_rows if r.split("`")[1] not in existing]
    if new_rows:
        head = head.rstrip("\n") + "\n" + "\n".join(new_rows) + "\n"
    catalog.write_text(head + marker + tail, encoding="utf-8")
    print(f"registered {len(CHAPTERS)} packages; catalog +{len(new_rows)} rows")


if __name__ == "__main__":
    main()
