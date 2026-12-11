#!/usr/bin/env python3
"""按 X（推特）的规则估算帖子长度，普通账号上限 280。

用法：
  python x_len.py posts.md     # 逐个统计 markdown 文件里的 ``` 代码块，按上方最近的标题命名
  python x_len.py -            # 统计标准输入里的一整段文本

计数规则（参照 twitter-text v3，略保守）：
  - U+0000–U+10FF、U+2000–U+200D、U+2010–U+201F、U+2032–U+2037 记 1（英文、数字、半角符号）
  - 其余字符记 2（中日韩文字、全角标点、emoji）
  - 链接（含不带 https:// 的 github.com/... 这类）统一记 23
  - emoji 变体选择符 U+FE0F 不计；键帽 emoji（1️⃣）会多算 1，结果偏保守
"""
import re
import sys

URL_RE = re.compile(r"(?:https?://)?(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}(?:/[^\s，。！？、；：）)」』\]]*)?")
LIMIT = 280


def char_weight(ch: str) -> int:
    c = ord(ch)
    if c <= 0x10FF or 0x2000 <= c <= 0x200D or 0x2010 <= c <= 0x201F or 0x2032 <= c <= 0x2037:
        return 1
    return 2


def x_len(text: str) -> int:
    text = text.replace("️", "")
    total = 0
    pos = 0
    for m in URL_RE.finditer(text):
        total += sum(char_weight(ch) for ch in text[pos:m.start()])
        total += 23
        pos = m.end()
    total += sum(char_weight(ch) for ch in text[pos:])
    return total


def blocks_with_titles(md: str):
    title = "(无标题)"
    lines = md.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("#"):
            title = line.lstrip("#").strip()
        if line.strip().startswith("```"):
            body = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                body.append(lines[i])
                i += 1
            yield title, "\n".join(body)
        i += 1


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    if sys.argv[1] == "-":
        n = x_len(sys.stdin.buffer.read().decode("utf-8", "replace").strip())
        print(f"{n} {'OK（免会员可发）' if n <= LIMIT else '超出 280（需 X Premium）'}")
        return
    with open(sys.argv[1], encoding="utf-8") as f:
        md = f.read()
    for title, body in blocks_with_titles(md):
        n = x_len(body.strip())
        flag = "OK  " if n <= LIMIT else "超出"
        print(f"{n:>5} {flag} {title}")


if __name__ == "__main__":
    main()
