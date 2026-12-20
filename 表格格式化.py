import pyperclip

text = ['<table>']

headers = []
max_col = 4
text.append('    <tr>')
for i in range(max_col):
    txt = input(f"请输入第{i+1}列表头：")
    if not txt:  # 直接回车，空输入，停止采集
        break
    headers.append(txt)

for i in headers:
        a = f'        <th>{i}</th>'
        text.append(a)
text.append('    </tr>')
while True: 
    text.append('    <tr>')
    for i in headers:   
        td=input('请输入内容：')
        b=f'        <td>{td}</td>'
        text.append(b) 
    text.append('    </tr>')
    if input('是否停止输入？(y/n)') == 'y':
        break
text.append('</table>')
pyperclip.copy('\n'.join(text))

print('已复制到剪贴板')
html_str = '\n'.join(text)
print(html_str)
input('按回车键退出')
