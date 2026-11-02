# 支持记录维护

`scope.json` 保存官方目标与四芯片状态，`tasks.json` 保存中英文任务名，`results.json` 保存真实执行。`upstream/lock.json` 锁定原件，`wheel.json` 锁定发行包 payload，`framework.json` 锁定 core/compat 源码。

支持页只放单测与任务矩阵，设备状态链接 validation 固定章节。`python tools/support_matrix.py --update` 同时生成双语支持与验证页。Host 执行保存为 Host 记录；设备支持需要新增经过审查的逐节点设备与独立对照协议。
