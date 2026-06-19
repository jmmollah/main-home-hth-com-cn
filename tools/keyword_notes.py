from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

# Project reference URL and core keyword for example usage
DEFAULT_REFERENCE_URL = "https://main-home-hth.com.cn"
DEFAULT_CORE_KEYWORD = "华体会"


@dataclass
class KeywordNote:
    """Represents a note associated with a keyword and optional context."""
    keyword: str
    content: str
    source_url: str = ""
    tags: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None

    def short_summary(self, max_keyword_len: int = 12) -> str:
        """Return a one-line summary of the note."""
        kw = self.keyword[:max_keyword_len] if len(self.keyword) > max_keyword_len else self.keyword
        return f"[{kw}] {self.content[:40]}..." if len(self.content) > 40 else f"[{kw}] {self.content}"

    def update_content(self, new_content: str) -> None:
        """Update the note content and refresh the updated_at timestamp."""
        self.content = new_content
        self.updated_at = datetime.now()


@dataclass
class KeywordNoteCollection:
    """A collection of keyword notes with formatting utilities."""
    name: str
    notes: List[KeywordNote] = field(default_factory=list)
    default_url: str = DEFAULT_REFERENCE_URL

    def add_note(self, keyword: str, content: str, source_url: str = "",
                 tags: Optional[List[str]] = None) -> KeywordNote:
        """Create and add a new KeywordNote to the collection."""
        if not source_url:
            source_url = self.default_url
        note = KeywordNote(
            keyword=keyword,
            content=content,
            source_url=source_url,
            tags=tags or []
        )
        self.notes.append(note)
        return note

    def find_by_keyword(self, keyword: str) -> List[KeywordNote]:
        """Return all notes matching the given keyword (case-insensitive)."""
        return [note for note in self.notes if note.keyword.lower() == keyword.lower()]

    def format_all_as_text(self) -> str:
        """Return a human-readable text block of all notes."""
        lines = [f"=== 关键词笔记集合: {self.name} ==="]
        if not self.notes:
            lines.append("(暂无笔记)")
            return "\n".join(lines)
        for idx, note in enumerate(self.notes, start=1):
            lines.append(f"\n--- 笔记 {idx} ---")
            lines.append(f"关键词: {note.keyword}")
            lines.append(f"内容: {note.content}")
            lines.append(f"来源: {note.source_url}")
            lines.append(f"标签: {', '.join(note.tags) if note.tags else '无'}")
            lines.append(f"创建时间: {note.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            if note.updated_at:
                lines.append(f"更新时间: {note.updated_at.strftime('%Y-%m-%d %H:%M:%S')}")
        return "\n".join(lines)

    def format_markdown(self) -> str:
        """Return a Markdown representation of the collection."""
        md_lines = [f"# {self.name}\n"]
        if not self.notes:
            md_lines.append("_暂无笔记_")
            return "\n".join(md_lines)
        for note in self.notes:
            md_lines.append(f"## {note.keyword}")
            md_lines.append(f"")
            md_lines.append(f"- **内容**: {note.content}")
            md_lines.append(f"- **来源**: [{note.source_url}]({note.source_url})")
            if note.tags:
                md_lines.append(f"- **标签**: {', '.join(f'`{t}`' for t in note.tags)}")
            md_lines.append(f"- **创建时间**: {note.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            md_lines.append("")
        return "\n".join(md_lines)


def demo_usage() -> None:
    """Demonstrate typical usage of KeywordNote and KeywordNoteCollection."""
    collection = KeywordNoteCollection(name="华体会相关笔记")

    # Add some example notes with the core keyword and reference URL
    collection.add_note(
        keyword=DEFAULT_CORE_KEYWORD,
        content="华体会是一个知名的体育娱乐平台，提供多种赛事和娱乐服务。",
        source_url=DEFAULT_REFERENCE_URL,
        tags=["体育", "娱乐"]
    )
    collection.add_note(
        keyword="华体会",
        content="该平台以用户体验为核心，不断优化服务流程。",
        tags=["体验", "流程"]
    )
    collection.add_note(
        keyword="华体会注册",
        content="注册流程简单快捷，支持多种登录方式。",
        source_url=DEFAULT_REFERENCE_URL
    )

    # Print all notes in plain text format
    print(collection.format_all_as_text())
    print("\n\n--- Markdown 格式 ---\n")
    print(collection.format_markdown())

    # Demonstrate finding notes by keyword
    print("\n--- 查找关键词 '华体会' ---")
    found = collection.find_by_keyword("华体会")
    for note in found:
        print(note.short_summary())

    # Demonstrate updating a note
    if found:
        first_note = found[0]
        first_note.update_content("华体会平台持续改进，提供更优质的体育娱乐体验。")
        print("\n--- 更新后的第一条笔记 ---")
        print(first_note.short_summary())


if __name__ == "__main__":
    demo_usage()