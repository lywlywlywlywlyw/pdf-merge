# PDF 合并工具

将多个 PDF 文件按文件名顺序合并为一个 PDF。单文件脚本，只依赖 pypdf，为「把一堆证件/材料按顺序合成一份」这类场景写的。

> ⚠️ 本仓库只包含代码，不包含任何 PDF 示例。请不要把包含个人信息的 PDF 提交到公开仓库。

## 环境要求

- Python 3.8+
- pypdf

## 快速开始

打开 CMD（命令提示符），依次输入：

```cmd
cd /d 你的目录
pip install pypdf
python merge_pdf.py
```

完成后会在当前目录生成 `合并结果.pdf`。

## 其他用法

```cmd
# 列出当前目录所有 PDF 文件
python merge_pdf.py -l

# 指定输出文件名
python merge_pdf.py -o 我的合并结果.pdf

# 按指定顺序合并
python merge_pdf.py -o out.pdf 01.pdf 02.pdf 03.pdf
```
