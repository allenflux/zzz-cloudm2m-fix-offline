
# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_0d13758cd6'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '.', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()
# custom_nodes/zzz_cloudm2m_fix/__init__.py
# ponytail: cloudm2m 用 Cloudflare TLS 指紋(JA3)bot 偵測 → 非瀏覽器 client 被限速到涓流、無 UA 直接 403。
# header 無解,改把 cloudm2m 流量委派給 curl_cffi(browser-impersonate TLS)。
# 方案 B:image 沒裝 curl_cffi,啟動時自裝(每 pod 每次重啟裝一次,需連外網)。
import os, sys, subprocess, importlib

HOSTS = tuple(h for h in os.environ.get("CLOUDM2M_HOSTS", "cloudm2m.org").split(",") if h)
IMP   = os.environ.get("CLOUDM2M_IMPERSONATE", "chrome")

def _ensure():
    try:
        import curl_cffi  # noqa
        return True
    except Exception:
        pass
    try:
        print("[cloudm2m_fix] curl_cffi 未裝,啟動時 pip 安裝中…")
        _om.skip_runtime_pip([sys.executable, "-m", "pip", "install", "--no-cache-dir", "-q", "curl_cffi"],
                       timeout=180, check=False)
        importlib.invalidate_caches()
        import curl_cffi  # noqa
        print("[cloudm2m_fix] curl_cffi 安裝完成")
        return True
    except Exception as e:
        print("[cloudm2m_fix] ❌ curl_cffi 安裝失敗,patch 失效:", e)
        return False

_ok = _ensure()
_cc = None
if _ok:
    try:
        from curl_cffi import requests as _cc
    except Exception as e:
        print("[cloudm2m_fix] ❌ import curl_cffi 失敗:", e)

def _hit(u):
    try: return any(h in str(u) for h in HOSTS)
    except Exception: return False

if _cc:
    try:
        import requests
        _orig = requests.sessions.Session.request
        def _req(self, method, url, **kw):
            if _hit(url):
                ck = {k: kw[k] for k in ("params","data","json","headers","timeout","allow_redirects","stream","cookies") if kw.get(k) is not None}
                return _cc.request(method, url, impersonate=IMP, **ck)
            return _orig(self, method, url, **kw)
        requests.sessions.Session.request = _req
    except Exception as e: print("[cloudm2m_fix] requests skip:", e)

    try:
        import io, urllib.request as U
        class _Resp(io.BytesIO):
            def __init__(self, r):
                super().__init__(r.content); self.status = r.status_code; self.headers = r.headers; self.url = r.url
            def getcode(self): return self.status
            def info(self):    return self.headers
        _oo = U.OpenerDirector.open
        def _open(self, full, data=None, timeout=U.socket._GLOBAL_DEFAULT_TIMEOUT):
            url = full.full_url if isinstance(full, U.Request) else full
            if _hit(url):
                return _Resp(_cc.get(url, impersonate=IMP))
            return _oo(self, full, data, timeout)
        U.OpenerDirector.open = _open
    except Exception as e: print("[cloudm2m_fix] urllib skip:", e)

NODE_CLASS_MAPPINGS = {}
if not _cc:
    print("[zzz_cloudm2m_fix] 离线模式已跳过启动期 pip install curl_cffi；当前代理未启用 (DISABLED)。"
          "如需启用 CLOUDM2M_HOSTS TLS 代理，请在容器基础镜像中预先安装 `curl_cffi`。")
print("[cloudm2m_fix] curl_cffi 模式 for", HOSTS, "impersonate=", IMP, "(active)" if _cc else "(DISABLED)")
