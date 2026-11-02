# 开发与维护

[中文](development.md) · [English](development.en.md)

升级时先固定官方提交与 wheel，更新原件和哈希后重新生成任务目录。新增任务默认未验证；删除、已验收来源变化需显式审查。工具回归覆盖来源篡改、后端身份、跳过伪成功、路径逃逸和生成页一致性。

```bash
python tools/catalog.py --update
python tools/support_matrix.py --update
python tools/run_host_tests.py
python -m build --no-isolation --outdir "$STATE/dist"
python tools/check_package.py --artifacts "$STATE/dist"
```

框架锁将安装后的 core/compat 文件逐一映射到固定源码，执行前后检查完整集合。依赖更新需要同时更新许可证、版本、wheel 与框架来源锁。
