# Part 1 使用的姓名数据

[makemore](https://github.com/karpathy/makemore#usage) 说明 names.txt 取自美国 Social Security Administration 的 2018 年姓名数据。参见 [SSA 的采集说明](https://www.ssa.gov/oact/babynames/background.html)。每行一个小写姓名，换行只用于分隔记录。训练时给每个姓名单独加边界。

上游仓库使用 [MIT 许可](https://github.com/karpathy/makemore/blob/master/LICENSE)。未在上游说明中找到针对姓名文件的单独许可声明，本项目选择只提供来源和下载方法。两个语料文件都留在本地。

在项目根目录用 PowerShell 下载缺失的文件，或手动保存[上游原文件](https://raw.githubusercontent.com/karpathy/makemore/master/names.txt) 到 `data/names.txt`。

```powershell
if (!(Test-Path data/names.txt)) {
    Invoke-WebRequest -Uri https://raw.githubusercontent.com/karpathy/makemore/master/names.txt -OutFile data/names.txt
}
Get-FileHash data/names.txt -Algorithm SHA256
```

本次运行的文件 SHA-256 为 `0A30B5557F192F32AB962680889AAC5F6FDA0F4CECF40A6D0B5694F58EA8CC4D`。换行格式也会影响哈希。运行 00 检查 32,033 条记录、27 个 Token 和 228,146 个样本。

## 暂未使用的 Tiny Shakespeare

[原始文本](https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt) 和[旧下载脚本](../scripts/download_dataset.py)保留供以后探索连续语料。那种任务保留空白、换行和标点，句点有自己的文本含义。若按位置切分训练段与验证段，应在各段内独立滑窗。
