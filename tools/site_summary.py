import re
from dataclasses import dataclass, field
from typing import List, Dict

@dataclass
class SiteEntry:
    url: str
    keywords: List[str]
    tags: List[str]
    description: str

    def generate_summary(self) -> Dict[str, object]:
        return {
            "site_address": self.url,
            "primary_terms": self.keywords,
            "labels": self.tags,
            "overview": self.description,
            "domain_root": self._extract_domain()
        }

    def _extract_domain(self) -> str:
        match = re.search(r'https?://([^/]+)', self.url)
        return match.group(1) if match else "unknown"

class SiteRepository:
    def __init__(self):
        self._entries: List[SiteEntry] = self._load_default_sites()

    def _load_default_sites(self) -> List[SiteEntry]:
        return [
            SiteEntry(
                url="https://pc-holdemapp.com",
                keywords=["德州扑克app", "扑克游戏", "手机版"],
                tags=["棋牌", "手机应用", "娱乐"],
                description="提供专业德州扑克游戏平台，包含多种赛事与练习模式。"
            ),
            SiteEntry(
                url="https://example-poker.org",
                keywords=["扑克策略", "德州技巧"],
                tags=["教程", "策略"],
                description="免费学习德州扑克进阶技巧与概率分析。"
            ),
            SiteEntry(
                url="https://poker-room.demo",
                keywords=["线上扑克", "牌局"],
                tags=["在线游戏", "社区"],
                description="全球玩家实时对战，体验真正竞技乐趣。"
            )
        ]

    def all_entries(self) -> List[SiteEntry]:
        return self._entries

    def filter_by_keyword_partial(self, partial_term: str) -> List[SiteEntry]:
        result = []
        for entry in self._entries:
            for kw in entry.keywords:
                if partial_term.lower() in kw.lower():
                    result.append(entry)
                    break
        return result

def format_summary_report(entries: List[SiteEntry]) -> str:
    lines = []
    lines.append("=" * 60)
    lines.append("       站点结构化摘要报告")
    lines.append("=" * 60)
    for idx, entry in enumerate(entries, start=1):
        summary = entry.generate_summary()
        lines.append(f"\n--- 条目 {idx} ---")
        lines.append(f"  域名: {summary['domain_root']}")
        lines.append(f"  URL: {summary['site_address']}")
        lines.append(f"  核心关键词: {', '.join(summary['primary_terms'])}")
        lines.append(f"  标签: {', '.join(summary['labels'])}")
        lines.append(f"  简要说明: {summary['overview']}")
    lines.append("\n" + "=" * 60)
    return "\n".join(lines)

def main():
    repo = SiteRepository()
    all_sites = repo.all_entries()
    print(">>> 全部站点摘要：")
    print(format_summary_report(all_sites))

    print("\n\n>>> 筛选关键词包含「德州」的站点：")
    filtered = repo.filter_by_keyword_partial("德州")
    if filtered:
        print(format_summary_report(filtered))
    else:
        print("  未找到匹配条目。")

if __name__ == "__main__":
    main()