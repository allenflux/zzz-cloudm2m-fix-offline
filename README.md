<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="CloudM2M Fix · 为指定站点的素材下载切换请求方式"></h1>

<p align="center"><a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a></p>

这是在 ComfyUI 启动时加载的网络兼容扩展。匹配配置规则的下载请求会交给 curl_cffi 处理，使用时可通过启动日志确认扩展是否生效。

## 使用示例

![配置需要匹配的站点 → 启动图形工作流服务 → 检查扩展加载日志 → 读取指定站点素材](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.0.3**　·　**界面或启动扩展**　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install zzz-cloudm2m-fix-offline@1.0.3 --mode local --no-deps --exit-on-fail
```

## 参考资料

[打包说明](PACKAGING.md)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# zzz-cloudm2m-fix-offline

Offline-ready, memory-guarded ComfyUI custom node pack (`zzz_cloudm2m_fix`) prepared for air-gapped deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats (`0` call sites) via ComfyUI `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM checks.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `1` runtime pip call(s).
- **Offline-first model loading**: Enforced `local_files_only=True` on `0` HuggingFace loader/download call(s) (overridable via `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Public sanitization**: 屏蔽启动期pip install+缺失curl_cffi明确日志提示.
- **Built-in offline fallbacks**: none required.

## 必填配置项与缺省报错说明（Required Configuration）

本仓库公开化时已彻底清除内网地址与密钥默认值；运行时若以下必填项未配置，节点将直接抛出明确报错并指出缺失的环境变量/参数名：

| 配置项（环境变量 / 节点参数） | 说明 | 示例 / 备注 |
| --- | --- | --- |
| 镜像预装 `curl_cffi` + `CLOUDM2M_HOSTS` | 离线模式已禁用启动期 `pip install curl_cffi`；如需启用 TLS 代理请预先在镜像安装 `curl_cffi` | 默认目标域名 `cloudm2m.org` |


</details>
