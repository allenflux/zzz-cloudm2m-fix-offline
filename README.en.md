# CloudM2M Fix

[简体中文](README.md) · English

## About

Route downloads for configured sites through curl_cffi. The extension loads when ComfyUI starts and applies matching rules to outgoing requests.

**Features**

- Download URL matching with `CLOUDM2M_HOSTS`
- Downloads through `curl_cffi` for matching `requests` and `urllib` calls
- Startup logs showing whether the adapter is active

## Examples

<details>
<summary>Configure downloads for selected sites</summary>

![Configure downloads for selected sites (Chinese diagram)](docs-cn/art/workflow.svg)

</details>

## Usage

1. Configure the target sites.
2. Start the ComfyUI service.
3. Check the extension startup log.
4. Fetch an asset from a configured site.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install zzz-cloudm2m-fix-offline@1.0.3 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI to load the extension.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [Original documentation](README.md#original)
