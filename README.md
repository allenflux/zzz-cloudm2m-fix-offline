# CloudM2M Fix

简体中文 · [English](README.en.md)

## 简介

这是在 ComfyUI 启动时加载的网络兼容扩展。

**主要功能**

- 通过 `CLOUDM2M_HOSTS` 限定需要适配的下载地址
- 匹配的 `requests` 和 `urllib` 下载由 `curl_cffi` 处理
- 启动日志显示适配功能是否已启用

## 示例

<details>
<summary>为指定站点配置下载方式</summary>

![为指定站点配置下载方式](docs-cn/art/workflow.svg)

</details>

## 使用方法

在启动前配置需要匹配的站点，扩展加载后会将相应下载请求交给 curl_cffi 处理。先看启动日志确认加载状态，再用目标站点的一份素材检查读取结果。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install zzz-cloudm2m-fix-offline@1.0.3 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后加载扩展。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md)

<a name="original"></a>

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
