# Git、命令行与 Linux 基础

Git 保存文件历史。先检查状态和差异，再提交自己负责的文件；不要把密钥、虚拟环境或数据库文件提交进仓库。

```bash
git status
git diff
git add README.md
git commit -m "docs: update notes"
```

Windows PowerShell 使用 Get-Location、Get-ChildItem；Linux 常用 pwd、ls、cat。路径中有空格时使用引号。删除或覆盖文件前确认目标，不要对不理解的命令直接执行。

练习：在练习仓库修改一个文件，查看差异后提交，再用 git log 查看历史。

[Git 官方文档](https://git-scm.com/docs)
