import pyperclip

def main():
    print("=== 有序列表 HTML 生成器 ===")
    print("逐行输入内容，直接回车（空行）结束输入\n")
    items = []
    while True:
        line = input("> ").strip()
        if not line:
            break
        items.append(line)

    if not items:
        print("没有输入任何内容，退出。")
        return

    html_parts = ["<ol style='column-count:2'>"]
    for it in items:
        # 转义 & < > " 防止html错乱
        safe = it.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
        html_parts.append(f"  <li>{safe}</li>")
    html_parts.append("</ol>")
    result = "\n".join(html_parts)

    print("\n===== 生成的 HTML =====")
    print(result)
    pyperclip.copy(result)
    print("\n✅ 已经复制到剪贴板！")


if __name__ == "__main__":
    main()
input('输入回车键关闭')
